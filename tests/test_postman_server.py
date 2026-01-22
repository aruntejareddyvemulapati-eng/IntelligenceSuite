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


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
