"""Example: Test APIs using Postman integration."""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from mcp_servers.postman_server import postman_server
from agents.intelligence_agent import intelligence_agent
from utils.logger import setup_logger

# Setup logger
logger = setup_logger("example_postman", level="INFO")


async def list_collections():
    """Example of listing Postman collections."""
    print("=" * 60)
    print("Example 1: List Postman Collections")
    print("=" * 60)
    
    query = "List all my Postman collections"
    print(f"\n📝 Query: {query}")
    print("-" * 60)
    
    result = await postman_server.handle_query(query)
    
    if result.get("success"):
        data = result.get("data", {})
        collections = data.get("collections", [])
        
        print(f"✅ Found {len(collections)} collections:\n")
        
        for i, collection in enumerate(collections, 1):
            print(f"{i}. {collection.get('name')}")
            print(f"   ID: {collection.get('id')}")
            print(f"   Updated: {collection.get('updatedAt')}")
            print()
    else:
        print(f"❌ Error: {result.get('message')}")


async def run_collection():
    """Example of running a Postman collection."""
    print("=" * 60)
    print("Example 2: Run Postman Collection")
    print("=" * 60)
    
    query = "Run the authentication tests"
    print(f"\n🧪 Query: {query}")
    print("-" * 60)
    print("Running tests... (this may take a moment)\n")
    
    result = await postman_server.handle_query(query)
    
    if result.get("success"):
        data = result.get("data", {})
        summary = data.get("summary", {})
        
        print(f"✅ Test Run Completed\n")
        print(f"Run ID: {data.get('run_id')}")
        print(f"Status: {data.get('status')}")
        print(f"Duration: {data.get('duration')}")
        print(f"\n📊 Results:")
        print(f"  Total Requests: {summary.get('total_requests')}")
        print(f"  Failed Requests: {summary.get('failed_requests')}")
        print(f"  Success Rate: {summary.get('success_rate')}")
        print(f"  Total Assertions: {summary.get('total_assertions')}")
        print(f"  Failed Assertions: {summary.get('failed_assertions')}")
        print(f"\n{data.get('verdict')}")
        
        # Show some execution details
        executions = data.get("executions", [])
        if executions:
            print(f"\n📋 Sample Test Executions:")
            for i, execution in enumerate(executions[:3], 1):
                item = execution.get("item", {})
                response = execution.get("response", {})
                print(f"  {i}. {item.get('name')}")
                print(f"     Status: {response.get('code')} {response.get('status')}")
                print(f"     Response Time: {response.get('responseTime')}ms")
    else:
        print(f"❌ Error: {result.get('message')}")


async def list_environments():
    """Example of listing Postman environments."""
    print("\n" + "=" * 60)
    print("Example 3: List Postman Environments")
    print("=" * 60)
    
    query = "Show me available environments"
    print(f"\n🌍 Query: {query}")
    print("-" * 60)
    
    result = await postman_server.handle_query(query)
    
    if result.get("success"):
        data = result.get("data", {})
        environments = data.get("environments", [])
        
        print(f"✅ Found {len(environments)} environments:\n")
        
        for i, env in enumerate(environments, 1):
            print(f"{i}. {env.get('name')}")
            print(f"   ID: {env.get('id')}")
            print()
    else:
        print(f"❌ Error: {result.get('message')}")


async def query_via_agent():
    """Example of querying through Intelligence Agent."""
    print("=" * 60)
    print("Example 4: Postman Queries via Intelligence Agent")
    print("=" * 60)
    
    queries = [
        "What Postman collections do I have?",
        "Test my API endpoints",
    ]
    
    for query in queries:
        print(f"\n🤖 Agent Query: {query}")
        print("-" * 60)
        
        result = await intelligence_agent.process_query(query)
        
        print(f"   Query Type: {result.get('query_type')}")
        print(f"   Source: {result.get('source')}")
        print(f"   Summary: {result.get('summary')}")


async def demonstrate_capabilities():
    """Demonstrate Postman server capabilities."""
    print("\n" + "=" * 60)
    print("Postman Server Capabilities")
    print("=" * 60)
    
    capabilities = postman_server.get_capabilities()
    
    print("\nThis server can:")
    for cap in capabilities:
        print(f"  ✓ {cap.replace('_', ' ').title()}")
    
    # Show metadata
    print("\n" + "=" * 60)
    print("Server Metadata")
    print("=" * 60)
    
    metadata = postman_server.get_metadata()
    print(f"Name: {metadata.get('name')}")
    print(f"Version: {metadata.get('version')}")
    print(f"Status: {metadata.get('status')}")
    print(f"Requests Handled: {metadata.get('request_count')}")


async def main():
    """Run all examples."""
    print("\n🚀 Postman Integration Examples")
    print("Using simulated API responses for demonstration\n")
    
    try:
        # Run examples
        await list_collections()
        await run_collection()
        await list_environments()
        await query_via_agent()
        await demonstrate_capabilities()
        
        print("\n✅ All examples completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
