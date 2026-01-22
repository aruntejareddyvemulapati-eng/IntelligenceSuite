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


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
