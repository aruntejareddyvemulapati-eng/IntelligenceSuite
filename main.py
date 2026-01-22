"""
Intelligence Suite - Main Entry Point

A comprehensive AI-powered DevOps intelligence platform that integrates
DataDog monitoring, Postman API testing, and repository analysis through
natural language interfaces.
"""

import asyncio
import argparse
import sys
from pathlib import Path

from agents.intelligence_agent import intelligence_agent
from mcp_servers.datadog_server import datadog_server
from mcp_servers.postman_server import postman_server
from utils.logger import setup_logger

# Setup logger
logger = setup_logger("intelligence_suite", level="INFO", log_file="./data/intelligence_suite.log")


async def interactive_mode():
    """Run in interactive mode."""
    print("\n" + "=" * 70)
    print("Intelligence Suite - Interactive Mode")
    print("=" * 70)
    print("\nAsk questions about:")
    print("  • Monitoring (DataDog): metrics, logs, alerts")
    print("  • API Testing (Postman): collections, test runs, environments")
    print("\nType 'help' for more info, 'quit' or 'exit' to exit.\n")
    
    while True:
        try:
            # Get user input
            query = input("💬 You: ").strip()
            
            if not query:
                continue
            
            # Handle special commands
            if query.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!")
                break
            
            elif query.lower() == 'help':
                print_help()
                continue
            
            elif query.lower() == 'stats':
                print_statistics()
                continue
            
            elif query.lower() == 'health':
                await print_health()
                continue
            
            # Process the query
            print("\n🤔 Processing...\n")
            result = await intelligence_agent.process_query(query)
            
            # Display result
            print(f"🤖 Intelligence Suite:")
            print(f"   Type: {result.get('query_type', 'unknown')}")
            print(f"   {result.get('summary', 'Query processed')}")
            print()
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Interrupted by user")
            break
        except Exception as e:
            logger.error(f"Error in interactive mode: {e}")
            print(f"\n❌ Error: {e}\n")


def print_help():
    """Print help information."""
    print("\n" + "─" * 70)
    print("Available Commands:")
    print("─" * 70)
    print("  help   - Show this help message")
    print("  stats  - Show usage statistics")
    print("  health - Check system health")
    print("  quit   - Exit the application")
    print("\nExample Queries:")
    print("  • Show me CPU usage for the last hour")
    print("  • List all Postman collections")
    print("  • What are the current alerts?")
    print("  • Run the authentication tests")
    print("─" * 70)
    print()


def print_statistics():
    """Print usage statistics."""
    stats = intelligence_agent.get_statistics()
    
    print("\n" + "─" * 70)
    print("Usage Statistics")
    print("─" * 70)
    print(f"Total Queries: {stats.get('total_queries', 0)}")
    print(f"Successful: {stats.get('successful_queries', 0)}")
    print(f"Success Rate: {stats.get('success_rate', 'N/A')}")
    
    queries_by_type = stats.get('queries_by_type', {})
    if queries_by_type:
        print("\nQueries by Type:")
        for qtype, count in queries_by_type.items():
            print(f"  • {qtype}: {count}")
    
    print(f"\nServer Requests:")
    print(f"  • DataDog: {stats.get('datadog_requests', 0)}")
    print(f"  • Postman: {stats.get('postman_requests', 0)}")
    print("─" * 70)
    print()


async def print_health():
    """Print health status."""
    health = await intelligence_agent.get_health_status()
    
    print("\n" + "─" * 70)
    print("System Health")
    print("─" * 70)
    
    datadog_health = health.get('datadog_server', {})
    print(f"DataDog Server: {datadog_health.get('status', 'unknown')}")
    print(f"  Uptime: {datadog_health.get('uptime_seconds', 0):.2f}s")
    
    postman_health = health.get('postman_server', {})
    print(f"Postman Server: {postman_health.get('status', 'unknown')}")
    print(f"  Uptime: {postman_health.get('uptime_seconds', 0):.2f}s")
    
    print("─" * 70)
    print()


async def query_mode(query: str):
    """Process a single query and exit."""
    print(f"\n📝 Query: {query}")
    print("─" * 70)
    
    result = await intelligence_agent.process_query(query)
    
    print(f"Type: {result.get('query_type')}")
    print(f"Summary: {result.get('summary')}")
    
    print()


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Intelligence Suite - AI-Powered DevOps Intelligence Platform",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                           # Interactive mode
  %(prog)s -q "Show CPU usage"       # Single query
  %(prog)s -a /path/to/repo          # Analyze repository
  %(prog)s --demo                     # Run demo
        """
    )
    
    parser.add_argument(
        '-i', '--interactive',
        action='store_true',
        help='Run in interactive mode (default)'
    )
    
    parser.add_argument(
        '-q', '--query',
        type=str,
        help='Process a single query and exit'
    )
    
    parser.add_argument(
        '--demo',
        action='store_true',
        help='Run comprehensive demo'
    )
    
    parser.add_argument(
        '--stats',
        action='store_true',
        help='Show statistics and exit'
    )
    
    parser.add_argument(
        '--health',
        action='store_true',
        help='Check health and exit'
    )
    
    args = parser.parse_args()
    
    # Print banner
    print("\n" + "🚀" * 35)
    print("\n   INTELLIGENCE SUITE")
    print("   AI-Powered DevOps Intelligence Platform")
    print("\n" + "🚀" * 35)
    
    try:
        # Handle different modes
        if args.demo:
            # Run demo
            from examples.intelligence_suite_demo import main as demo_main
            asyncio.run(demo_main())
        
        elif args.stats:
            print_statistics()
        
        elif args.health:
            asyncio.run(print_health())
        
        elif args.query:
            asyncio.run(query_mode(args.query))
        
        else:
            # Default to interactive mode
            asyncio.run(interactive_mode())
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"\n❌ Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
