"""Tests for DataDog MCP Server."""

import pytest
import asyncio
from mcp_servers.datadog_server import DataDogServer


@pytest.fixture
def datadog_server():
    """Create a DataDog server instance for testing."""
    return DataDogServer()


@pytest.mark.asyncio
async def test_server_initialization(datadog_server):
    """Test DataDog server initialization."""
    assert datadog_server.name == "DataDog"
    assert datadog_server.version == "1.0.0"
    assert datadog_server.request_count == 0


@pytest.mark.asyncio
async def test_capabilities(datadog_server):
    """Test that server reports correct capabilities."""
    capabilities = datadog_server.get_capabilities()
    
    assert isinstance(capabilities, list)
    assert "query_metrics" in capabilities
    assert "search_logs" in capabilities
    assert "list_monitors" in capabilities


@pytest.mark.asyncio
async def test_metrics_query(datadog_server):
    """Test metrics query handling."""
    query = "Show me CPU usage for the last hour"
    result = await datadog_server.handle_query(query)
    
    assert result.get("success") is True
    assert "data" in result
    assert datadog_server.request_count == 1


@pytest.mark.asyncio
async def test_logs_query(datadog_server):
    """Test logs query handling."""
    query = "Find error logs from the API service"
    result = await datadog_server.handle_query(query)
    
    assert result.get("success") is True
    assert "data" in result


@pytest.mark.asyncio
async def test_monitors_query(datadog_server):
    """Test monitors query handling."""
    query = "List all active monitors"
    result = await datadog_server.handle_query(query)
    
    assert result.get("success") is True
    assert "data" in result


@pytest.mark.asyncio
async def test_query_intent_parsing(datadog_server):
    """Test query intent parsing."""
    # Metrics query
    assert datadog_server._parse_query_intent("CPU usage") == "metrics"
    
    # Logs query
    assert datadog_server._parse_query_intent("show me error logs") == "logs"
    
    # Monitors query
    assert datadog_server._parse_query_intent("list monitors") == "monitors"


@pytest.mark.asyncio
async def test_health_check(datadog_server):
    """Test health check functionality."""
    health = await datadog_server.health_check()
    
    assert health.get("status") == "healthy"
    assert health.get("server") == "DataDog"
    assert "uptime_seconds" in health


@pytest.mark.asyncio
async def test_metadata(datadog_server):
    """Test metadata retrieval."""
    metadata = datadog_server.get_metadata()
    
    assert metadata.get("name") == "DataDog"
    assert metadata.get("version") == "1.0.0"
    assert metadata.get("status") == "active"
    assert "capabilities" in metadata


def test_time_range_extraction(datadog_server):
    """Test time range extraction from queries."""
    assert datadog_server._extract_time_range("last 2 hours") == 7200
    assert datadog_server._extract_time_range("last 30 minutes") == 1800
    assert datadog_server._extract_time_range("last 1 day") == 86400


@pytest.mark.asyncio
async def test_multiple_queries_increment_count(datadog_server):
    """Test that request count increments correctly."""
    initial_count = datadog_server.request_count
    
    await datadog_server.handle_query("Show CPU usage")
    assert datadog_server.request_count == initial_count + 1
    
    await datadog_server.handle_query("Show memory usage")
    assert datadog_server.request_count == initial_count + 2


def test_metric_query_extraction(datadog_server):
    """Test extraction of metric types from queries."""
    assert datadog_server._extract_metric_query("Show CPU usage") == "system.cpu.user"
    assert datadog_server._extract_metric_query("Check memory usage") == "system.mem.used"
    assert datadog_server._extract_metric_query("Monitor disk usage") == "system.disk.used"
    assert datadog_server._extract_metric_query("API latency") == "http.request.latency"
    assert datadog_server._extract_metric_query("system load") == "system.load.1"


def test_log_query_extraction(datadog_server):
    """Test extraction of log search terms from queries."""
    result = datadog_server._extract_log_query("Show me error logs from API service")
    assert "error" in result
    assert "logs" in result
    assert "api" in result or "service" in result


def test_limit_extraction(datadog_server):
    """Test extraction of result limits from queries."""
    assert datadog_server._extract_limit("Show me 100 logs") == 100
    assert datadog_server._extract_limit("Get 25 results") == 25
    assert datadog_server._extract_limit("Show all entries") == 50  # default


@pytest.mark.asyncio
async def test_general_query_response(datadog_server):
    """Test handling of general/unclear queries."""
    query = "What can you do?"
    result = await datadog_server.handle_query(query)
    
    assert result.get("success") is True
    assert "data" in result
    data = result.get("data", {})
    assert "examples" in data


@pytest.mark.asyncio
async def test_query_with_context(datadog_server):
    """Test query handling with additional context."""
    query = "Show me metrics"
    context = {"time_range": 7200, "metric_name": "custom.metric"}
    result = await datadog_server.handle_query(query, context)
    
    assert result.get("success") is True
    assert "data" in result


def test_intent_parsing_edge_cases(datadog_server):
    """Test intent parsing with edge cases."""
    # Mixed keywords
    assert datadog_server._parse_query_intent("Show CPU and monitor alerts") == "metrics"
    
    # Case insensitive
    assert datadog_server._parse_query_intent("SHOW ME LOGS") == "logs"
    
    # Unknown intent
    assert datadog_server._parse_query_intent("hello world") == "general"


@pytest.mark.asyncio
async def test_memory_metrics_query(datadog_server):
    """Test memory-specific metrics query."""
    query = "Show me memory usage for the last 30 minutes"
    result = await datadog_server.handle_query(query)
    
    assert result.get("success") is True
    assert "data" in result


@pytest.mark.asyncio
async def test_disk_metrics_query(datadog_server):
    """Test disk-specific metrics query."""
    query = "Check disk usage"
    result = await datadog_server.handle_query(query)
    
    assert result.get("success") is True


@pytest.mark.asyncio
async def test_latency_metrics_query(datadog_server):
    """Test latency metrics query."""
    query = "Show API latency for the last hour"
    result = await datadog_server.handle_query(query)
    
    assert result.get("success") is True


def test_time_range_with_multiple_hours(datadog_server):
    """Test time range extraction with various hour values."""
    assert datadog_server._extract_time_range("last 5 hours") == 18000
    assert datadog_server._extract_time_range("past 24 hours") == 86400
    

def test_time_range_with_minutes(datadog_server):
    """Test time range extraction with minute values."""
    assert datadog_server._extract_time_range("last 5 minutes") == 300
    assert datadog_server._extract_time_range("past 15 minutes") == 900


def test_time_range_with_days(datadog_server):
    """Test time range extraction with day values."""
    assert datadog_server._extract_time_range("last 3 days") == 259200
    assert datadog_server._extract_time_range("past 7 days") == 604800


@pytest.mark.asyncio
async def test_logs_query_with_limit(datadog_server):
    """Test logs query with specific limit."""
    query = "Show me 100 error logs"
    result = await datadog_server.handle_query(query)
    
    assert result.get("success") is True


@pytest.mark.asyncio
async def test_error_handling(datadog_server):
    """Test error handling in query processing."""
    # This should not raise an exception
    result = await datadog_server.handle_query("")
    assert "success" in result or "error" in result


@pytest.mark.asyncio
async def test_capabilities_completeness(datadog_server):
    """Test that all documented capabilities are present."""
    capabilities = datadog_server.get_capabilities()
    
    expected_capabilities = [
        "query_metrics",
        "search_logs",
        "list_monitors",
        "get_events",
        "analyze_performance",
        "natural_language_query"
    ]
    
    for cap in expected_capabilities:
        assert cap in capabilities, f"Missing capability: {cap}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
