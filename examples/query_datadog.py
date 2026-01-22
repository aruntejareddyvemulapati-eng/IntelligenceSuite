"""Example: Query DataDog metrics using natural language."""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from mcp_servers.datadog_server import datadog_server
from agents.intelligence_agent import intelligence_agent
from utils.logger import setup_logger

# Setup logger
logger = setup_logger("example_datadog", level="INFO")


async def query_datadog_direct():
    """Example of directly querying DataDog server."""
    print("=" * 60)
    print("Example 1: Direct DataDog Server Queries")
    print("=" * 60)
    
    queries = [
        "Show me CPU usage for the last hour",
        "Find error logs from the API service",
        "List all active monitors"
    ]
    
    for query in queries:
        print(f"\n📊 Query: {query}")
        print("-" * 60)
        
        result = await datadog_server.handle_query(query)
        
        if result.get("success"):
            print(f"✅ {result.get('message')}")
            data = result.get("data", {})
            
            # Display relevant info based on query type
            if "series" in data:
                series = data["series"][0] if data["series"] else {}
                points = series.get("points", [])
                print(f"   Metric: {series.get('metric')}")
                print(f"   Data points: {len(points)}")
                if points:
                    print(f"   Latest value: {points[-1][1]:.2f}")
            
            elif "data" in data:
                logs = data.get("data", [])
                print(f"   Found {len(logs)} log entries")
                if logs:
                    print(f"   Latest log: {logs[0].get('message', 'N/A')[:80]}")
            
            elif isinstance(data, list):
                print(f"   Found {len(data)} monitors")
                for monitor in data[:3]:
                    print(f"   • {monitor.get('name')} - {monitor.get('overall_state')}")
        else:
            print(f"❌ Error: {result.get('message')}")


async def query_datadog_via_agent():
    """Example of querying DataDog through Intelligence Agent."""
    print("\n" + "=" * 60)
    print("Example 2: DataDog Queries via Intelligence Agent")
    print("=" * 60)
    
    queries = [
        "What's the current CPU performance?",
        "Show me recent error logs",
        "Are there any active alerts?"
    ]
    
    for query in queries:
        print(f"\n🤖 Agent Query: {query}")
        print("-" * 60)
        
        result = await intelligence_agent.process_query(query)
        
        print(f"   Query Type: {result.get('query_type')}")
        print(f"   Source: {result.get('source')}")
        print(f"   Summary: {result.get('summary')}")
        
        # Show additional context if available
        if "additional_context" in result:
            context = result["additional_context"]
            print(f"   Retrieved {context.get('retrieved_documents', 0)} related documents")


async def demonstrate_health_check():
    """Demonstrate health check functionality."""
    print("\n" + "=" * 60)
    print("Example 3: Health Check")
    print("=" * 60)
    
    health = await datadog_server.health_check()
    
    print(f"Status: {health.get('status')}")
    print(f"Server: {health.get('server')}")
    print(f"Uptime: {health.get('uptime_seconds', 0):.2f} seconds")
    print(f"Requests handled: {health.get('request_count')}")


async def main():
    """Run all examples."""
    print("\n🚀 DataDog Integration Examples")
    print("Using simulated API responses for demonstration\n")
    
    try:
        # Run examples
        await query_datadog_direct()
        await query_datadog_via_agent()
        await demonstrate_health_check()
        
        # Show capabilities
        print("\n" + "=" * 60)
        print("DataDog Server Capabilities")
        print("=" * 60)
        capabilities = datadog_server.get_capabilities()
        for cap in capabilities:
            print(f"  ✓ {cap}")
        
        print("\n✅ All examples completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
