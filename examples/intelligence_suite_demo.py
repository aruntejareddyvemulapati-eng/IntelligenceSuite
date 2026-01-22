"""
Comprehensive demo of the Intelligence Suite.

Demonstrates the power of the Intelligence Agent orchestrating
DataDog monitoring, Postman API testing, and repository analysis.
"""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.intelligence_agent import intelligence_agent
from utils.logger import setup_logger

# Setup logger
logger = setup_logger("intelligence_demo", level="INFO")


async def demonstrate_intelligent_routing():
    """Demonstrate how the Intelligence Agent routes queries."""
    print("=" * 70)
    print("Intelligence Suite - Intelligent Query Routing Demo")
    print("=" * 70)
    print("\nThe Intelligence Agent automatically routes queries to the")
    print("appropriate backend (DataDog, Postman, or Repository Mapper)")
    print("based on natural language understanding.\n")
    
    queries = [
        # Monitoring queries
        {
            "query": "What's the current CPU usage across our servers?",
            "expected_type": "monitoring"
        },
        # API testing queries
        {
            "query": "Run the authentication API tests in Postman",
            "expected_type": "api_testing"
        },
        # Code analysis queries
        {
            "query": "Where is the authentication logic in our codebase?",
            "expected_type": "code_analysis"
        },
        # Multi-domain query
        {
            "query": "Show me API test results and monitor the error rates",
            "expected_type": "multi_domain"
        }
    ]
    
    for i, item in enumerate(queries, 1):
        query = item["query"]
        expected = item["expected_type"]
        
        print(f"\n{'─' * 70}")
        print(f"Query #{i}: {query}")
        print(f"Expected Type: {expected}")
        print(f"{'─' * 70}")
        
        result = await intelligence_agent.process_query(query)
        
        actual_type = result.get("query_type", "unknown")
        source = result.get("source", result.get("sources", []))
        summary = result.get("summary", "")
        
        # Show routing result
        routing_correct = "✅" if actual_type == expected else "⚠️"
        print(f"{routing_correct} Routed to: {actual_type}")
        print(f"   Source(s): {source}")
        print(f"   Summary: {summary}")
        
        # Show additional context if available
        if "additional_context" in result:
            context = result["additional_context"]
            docs_count = context.get("retrieved_documents", 0)
            print(f"   📚 Retrieved {docs_count} contextual documents from knowledge base")


async def demonstrate_multi_domain_queries():
    """Demonstrate queries that span multiple domains."""
    print("\n\n" + "=" * 70)
    print("Multi-Domain Query Processing")
    print("=" * 70)
    print("\nThe Intelligence Agent can handle complex queries that require")
    print("information from multiple sources simultaneously.\n")
    
    queries = [
        "Show me the API monitoring metrics and run the tests",
        "What's the code structure and what are the current alerts?",
        "Analyze repository and show Postman collections"
    ]
    
    for query in queries:
        print(f"\n{'─' * 70}")
        print(f"Multi-Domain Query: {query}")
        print(f"{'─' * 70}")
        
        result = await intelligence_agent.process_query(query)
        
        if result.get("query_type") == "multi_domain":
            sources = result.get("sources", [])
            print(f"✅ Successfully queried {len(sources)} domains:")
            for source in sources:
                print(f"   • {source}")
            
            summary = result.get("summary", "")
            print(f"\n   Combined Summary: {summary}")
        else:
            print(f"   Routed to single domain: {result.get('query_type')}")


async def demonstrate_context_awareness():
    """Demonstrate RAG-enhanced context awareness."""
    print("\n\n" + "=" * 70)
    print("Context-Aware Responses with RAG")
    print("=" * 70)
    print("\nThe system uses RAG (Retrieval Augmented Generation) to enhance")
    print("responses with relevant contextual information from the knowledge base.\n")
    
    # First, let's make some queries to populate context
    queries = [
        "Show me the system architecture",
        "What monitoring tools are integrated?",
        "How do I test APIs?"
    ]
    
    for query in queries:
        print(f"\n{'─' * 70}")
        print(f"Query: {query}")
        print(f"{'─' * 70}")
        
        result = await intelligence_agent.process_query(query)
        
        # Check for additional context
        if "additional_context" in result:
            context = result["additional_context"]
            relevant_info = context.get("relevant_info", [])
            
            print(f"✅ Query processed with enhanced context")
            print(f"   Retrieved {len(relevant_info)} relevant documents")
            
            if relevant_info:
                print(f"\n   Most relevant context:")
                for i, info in enumerate(relevant_info[:2], 1):
                    score = info.get("score", 0)
                    content = info.get("content", "")[:100]
                    source = info.get("source", "unknown")
                    print(f"   {i}. [Score: {score:.2f}, Source: {source}]")
                    print(f"      {content}...")
        
        summary = result.get("summary", "")
        if summary:
            print(f"\n   Answer: {summary}")


async def demonstrate_health_monitoring():
    """Demonstrate system health monitoring."""
    print("\n\n" + "=" * 70)
    print("System Health and Statistics")
    print("=" * 70)
    
    print("\n📊 Checking system health...\n")
    
    health = await intelligence_agent.get_health_status()
    
    print(f"Intelligence Agent: {health.get('agent', 'N/A')}")
    
    datadog_health = health.get('datadog_server', {})
    print(f"\nDataDog Server:")
    print(f"  Status: {datadog_health.get('status', 'N/A')}")
    print(f"  Uptime: {datadog_health.get('uptime_seconds', 0):.2f} seconds")
    print(f"  Requests: {datadog_health.get('request_count', 0)}")
    
    postman_health = health.get('postman_server', {})
    print(f"\nPostman Server:")
    print(f"  Status: {postman_health.get('status', 'N/A')}")
    print(f"  Uptime: {postman_health.get('uptime_seconds', 0):.2f} seconds")
    print(f"  Requests: {postman_health.get('request_count', 0)}")
    
    stats = health.get('statistics', {})
    print(f"\n📈 Usage Statistics:")
    print(f"  Total Queries: {stats.get('total_queries', 0)}")
    print(f"  Successful: {stats.get('successful_queries', 0)}")
    print(f"  Success Rate: {stats.get('success_rate', 'N/A')}")
    
    queries_by_type = stats.get('queries_by_type', {})
    if queries_by_type:
        print(f"\n  Queries by Type:")
        for qtype, count in queries_by_type.items():
            print(f"    • {qtype}: {count}")


async def interactive_demo():
    """Interactive demo mode."""
    print("\n\n" + "=" * 70)
    print("Interactive Demo Mode")
    print("=" * 70)
    print("\nTry asking questions about:")
    print("  • Monitoring: CPU usage, logs, alerts")
    print("  • API Testing: Collections, test runs, environments")
    print("  • Code Analysis: Repository structure, functions, dependencies")
    print("\nType 'quit' or 'exit' to end the demo.\n")
    
    sample_queries = [
        "What are the current system metrics?",
        "List my Postman collections",
        "Show me the repository structure"
    ]
    
    print("Sample queries you can try:")
    for i, query in enumerate(sample_queries, 1):
        print(f"  {i}. {query}")
    
    print("\n" + "─" * 70)
    
    # For demo purposes, we'll run through the sample queries
    # In a real interactive mode, you'd use input() here
    print("\n[Demo Mode: Running sample queries...]\n")
    
    for query in sample_queries:
        print(f"\n> {query}")
        print("─" * 70)
        
        result = await intelligence_agent.process_query(query)
        
        print(f"Type: {result.get('query_type')}")
        print(f"Summary: {result.get('summary')}")
        
        # Simulate user pressing enter
        await asyncio.sleep(1)
    
    print("\n[Demo completed]")


async def main():
    """Run the comprehensive demo."""
    print("\n" + "🚀" * 35)
    print("\n   INTELLIGENCE SUITE - COMPREHENSIVE DEMO")
    print("   AI-Powered DevOps Intelligence Platform")
    print("\n" + "🚀" * 35)
    
    print("\n📝 Note: Using simulated API responses for demonstration")
    print("   In production, connect real DataDog and Postman API keys\n")
    
    try:
        # Run all demonstrations
        await demonstrate_intelligent_routing()
        await demonstrate_multi_domain_queries()
        await demonstrate_context_awareness()
        await demonstrate_health_monitoring()
        await interactive_demo()
        
        # Final statistics
        print("\n\n" + "=" * 70)
        print("Demo Complete - Final Statistics")
        print("=" * 70)
        
        stats = intelligence_agent.get_statistics()
        print(f"\n✅ Successfully processed {stats.get('total_queries', 0)} queries")
        print(f"   Success Rate: {stats.get('success_rate', 'N/A')}")
        
        print("\n" + "🎉" * 35)
        print("\n   Thank you for exploring Intelligence Suite!")
        print("   Built for JumpCloud Hackathon 2024")
        print("\n" + "🎉" * 35)
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error during demo: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
