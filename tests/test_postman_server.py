"""Tests for Postman MCP Server."""

import pytest
import asyncio
from mcp_servers.postman_server import PostmanServer


@pytest.fixture
def postman_server():
    """Create a Postman server instance for testing."""
    return PostmanServer()


@pytest.mark.asyncio
async def test_server_initialization(postman_server):
    """Test Postman server initialization."""
    assert postman_server.name == "Postman"
    assert postman_server.version == "1.0.0"
    assert postman_server.request_count == 0


@pytest.mark.asyncio
async def test_capabilities(postman_server):
    """Test that server reports correct capabilities."""
    capabilities = postman_server.get_capabilities()
    
    assert isinstance(capabilities, list)
    assert "list_collections" in capabilities
    assert "run_collection" in capabilities
    assert "list_environments" in capabilities


@pytest.mark.asyncio
async def test_list_collections(postman_server):
    """Test listing collections."""
    query = "List all my Postman collections"
    result = await postman_server.handle_query(query)
    
    assert result.get("success") is True
    assert "data" in result
    data = result.get("data", {})
    assert "total_collections" in data


@pytest.mark.asyncio
async def test_run_collection(postman_server):
    """Test running a collection."""
    query = "Run the authentication tests"
    result = await postman_server.handle_query(query)
    
    assert result.get("success") is True
    assert "data" in result
    data = result.get("data", {})
    assert "run_id" in data
    assert "summary" in data


@pytest.mark.asyncio
async def test_list_environments(postman_server):
    """Test listing environments."""
    query = "Show me available environments"
    result = await postman_server.handle_query(query)
    
    assert result.get("success") is True
    assert "data" in result


@pytest.mark.asyncio
async def test_query_intent_parsing(postman_server):
    """Test query intent parsing."""
    # List collections
    assert postman_server._parse_query_intent("list collections") == "list_collections"
    
    # Run collection
    assert postman_server._parse_query_intent("run tests") == "run_collection"
    
    # Environments
    assert postman_server._parse_query_intent("show environments") == "environments"


@pytest.mark.asyncio
async def test_collection_id_extraction(postman_server):
    """Test collection ID extraction."""
    # From explicit ID
    query_with_id = "Run collection coll_123456"
    assert postman_server._extract_collection_id(query_with_id, None) == "coll_123456"
    
    # From context
    context = {"collection_id": "coll_999999"}
    assert postman_server._extract_collection_id("Run tests", context) == "coll_999999"


@pytest.mark.asyncio
async def test_health_check(postman_server):
    """Test health check functionality."""
    health = await postman_server.health_check()
    
    assert health.get("status") == "healthy"
    assert health.get("server") == "Postman"


def test_success_rate_calculation(postman_server):
    """Test success rate calculation."""
    stats = {"total": 10, "failed": 2}
    rate = postman_server._calculate_success_rate(stats)
    assert rate == "80.0%"
    
    stats = {"total": 0, "failed": 0}
    rate = postman_server._calculate_success_rate(stats)
    assert rate == "0%"


def test_verdict_generation(postman_server):
    """Test test verdict generation."""
    # All pass
    verdict = postman_server._get_verdict({"failed": 0}, {"failed": 0})
    assert "✅" in verdict
    
    # Some failures
    verdict = postman_server._get_verdict({"failed": 1}, {"failed": 3})
    assert "⚠️" in verdict
    
    # Many failures
    verdict = postman_server._get_verdict({"failed": 5}, {"failed": 10})
    assert "❌" in verdict


@pytest.mark.asyncio
async def test_multiple_collections_listing(postman_server):
    """Test that collections listing returns multiple items."""
    query = "Show all collections"
    result = await postman_server.handle_query(query)
    
    assert result.get("success") is True
    data = result.get("data", {})
    assert data.get("total_collections", 0) > 0
    assert "formatted_list" in data


@pytest.mark.asyncio
async def test_run_collection_with_explicit_id(postman_server):
    """Test running collection with explicit ID in query."""
    query = "Run collection coll_123456"
    result = await postman_server.handle_query(query)
    
    assert result.get("success") is True
    data = result.get("data", {})
    assert "run_id" in data
    assert "verdict" in data


@pytest.mark.asyncio
async def test_run_collection_by_name(postman_server):
    """Test running collection by name reference."""
    queries = [
        "Run authentication tests",
        "Execute user tests",
        "Start payment tests"
    ]
    
    for query in queries:
        result = await postman_server.handle_query(query)
        assert result.get("success") is True


def test_collection_id_from_auth_keyword(postman_server):
    """Test collection ID extraction from 'auth' keyword."""
    query = "Run auth tests"
    collection_id = postman_server._extract_collection_id(query, None)
    assert collection_id == "coll_123456"


def test_collection_id_from_user_keyword(postman_server):
    """Test collection ID extraction from 'user' keyword."""
    query = "Execute user API tests"
    collection_id = postman_server._extract_collection_id(query, None)
    assert collection_id == "coll_123457"


def test_collection_id_from_payment_keyword(postman_server):
    """Test collection ID extraction from 'payment' keyword."""
    query = "Run payment processing tests"
    collection_id = postman_server._extract_collection_id(query, None)
    assert collection_id == "coll_123458"


def test_duration_calculation(postman_server):
    """Test duration calculation between timestamps."""
    started = "2024-01-20T10:00:00.000Z"
    finished = "2024-01-20T10:00:30.000Z"
    duration = postman_server._calculate_duration(started, finished)
    assert "30" in duration


def test_duration_calculation_with_none(postman_server):
    """Test duration calculation with missing timestamps."""
    duration = postman_server._calculate_duration(None, None)
    assert duration == "Unknown"


@pytest.mark.asyncio
async def test_environments_listing(postman_server):
    """Test that environment listing includes details."""
    query = "List all environments"
    result = await postman_server.handle_query(query)
    
    assert result.get("success") is True
    data = result.get("data", {})
    assert "total_environments" in data
    assert "formatted_list" in data


@pytest.mark.asyncio
async def test_general_query_with_suggestions(postman_server):
    """Test general query returns helpful suggestions."""
    query = "What can I do with Postman?"
    result = await postman_server.handle_query(query)
    
    assert result.get("success") is True
    data = result.get("data", {})
    assert "examples" in data
    assert "suggestion" in data


def test_intent_parsing_variations(postman_server):
    """Test intent parsing with various phrasings."""
    # List variations
    assert postman_server._parse_query_intent("show collections") == "list_collections"
    assert postman_server._parse_query_intent("get collections") == "list_collections"
    assert postman_server._parse_query_intent("display all collections") == "list_collections"
    
    # Run variations
    assert postman_server._parse_query_intent("execute tests") == "run_collection"
    assert postman_server._parse_query_intent("start collection") == "run_collection"
    
    # Environment variations
    assert postman_server._parse_query_intent("show env") == "environments"
    assert postman_server._parse_query_intent("list variables") == "environments"


def test_success_rate_with_all_failures(postman_server):
    """Test success rate calculation with all failures."""
    stats = {"total": 10, "failed": 10}
    rate = postman_server._calculate_success_rate(stats)
    assert rate == "0.0%"


def test_success_rate_with_all_success(postman_server):
    """Test success rate calculation with all success."""
    stats = {"total": 20, "failed": 0}
    rate = postman_server._calculate_success_rate(stats)
    assert rate == "100.0%"


@pytest.mark.asyncio
async def test_multiple_requests_increment_count(postman_server):
    """Test that request count increments correctly."""
    initial_count = postman_server.request_count
    
    await postman_server.handle_query("List collections")
    assert postman_server.request_count == initial_count + 1
    
    await postman_server.handle_query("Show environments")
    assert postman_server.request_count == initial_count + 2
    
    await postman_server.handle_query("Run tests")
    assert postman_server.request_count == initial_count + 3


@pytest.mark.asyncio
async def test_query_with_context(postman_server):
    """Test query handling with additional context."""
    query = "Run tests"
    context = {"collection_id": "coll_custom_123", "environment": "production"}
    result = await postman_server.handle_query(query, context)
    
    assert result.get("success") is True


@pytest.mark.asyncio
async def test_capabilities_completeness(postman_server):
    """Test that all documented capabilities are present."""
    capabilities = postman_server.get_capabilities()
    
    expected_capabilities = [
        "list_collections",
        "run_collection",
        "list_environments",
        "manage_variables",
        "analyze_test_results",
        "natural_language_query"
    ]
    
    for cap in expected_capabilities:
        assert cap in capabilities, f"Missing capability: {cap}"


@pytest.mark.asyncio
async def test_metadata_structure(postman_server):
    """Test metadata contains all required fields."""
    metadata = postman_server.get_metadata()
    
    assert "name" in metadata
    assert "version" in metadata
    assert "status" in metadata
    assert "capabilities" in metadata
    assert "request_count" in metadata


@pytest.mark.asyncio
async def test_error_handling_empty_query(postman_server):
    """Test error handling with empty query."""
    result = await postman_server.handle_query("")
    assert "success" in result or "error" in result


def test_verdict_boundary_conditions(postman_server):
    """Test verdict generation at boundary conditions."""
    # Exactly at threshold
    verdict = postman_server._get_verdict({"failed": 2}, {"failed": 5})
    assert "⚠️" in verdict
    
    # Just over threshold
    verdict = postman_server._get_verdict({"failed": 3}, {"failed": 6})
    assert "❌" in verdict


@pytest.mark.asyncio
async def test_collection_run_includes_summary(postman_server):
    """Test that collection run includes detailed summary."""
    query = "Run authentication collection"
    result = await postman_server.handle_query(query)
    
    assert result.get("success") is True
    data = result.get("data", {})
    assert "summary" in data
    summary = data.get("summary", {})
    assert "total_requests" in summary
    assert "failed_requests" in summary
    assert "success_rate" in summary


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
