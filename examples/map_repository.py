"""Example: Analyze and map repository structure."""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.repo_mapper import repo_mapper
from utils.logger import setup_logger

# Setup logger
logger = setup_logger("example_repo_mapper", level="INFO")


def analyze_current_repository():
    """Example of analyzing the current repository."""
    print("=" * 60)
    print("Example 1: Analyze Current Repository")
    print("=" * 60)
    
    # Get the Intelligence Suite directory
    repo_path = Path(__file__).parent.parent
    
    print(f"\n📁 Analyzing repository: {repo_path}")
    print("-" * 60)
    
    # Perform analysis
    result = repo_mapper.analyze_repository(str(repo_path))
    
    if "error" in result:
        print(f"❌ Error: {result['error']}")
        return
    
    print(f"✅ Analysis completed in {result.get('analysis_time_seconds', 0):.2f} seconds\n")
    
    # Display file structure
    print("📊 File Structure:")
    file_structure = result.get("file_structure", {})
    print(f"  Total Files: {file_structure.get('total_files', 0)}")
    print(f"  Total Size: {file_structure.get('total_size_bytes', 0) / 1024:.2f} KB")
    
    file_types = file_structure.get("file_types", {})
    if file_types:
        print(f"\n  File Types:")
        for ext, count in sorted(file_types.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"    {ext or '(no ext)'}: {count} files")
    
    # Display metrics
    print("\n📈 Code Metrics:")
    metrics = result.get("metrics", {})
    print(f"  Python Files: {metrics.get('total_python_files', 0)}")
    print(f"  Total Functions: {metrics.get('total_functions', 0)}")
    print(f"  Total Classes: {metrics.get('total_classes', 0)}")
    print(f"  Avg Functions/File: {metrics.get('avg_functions_per_file', 0):.2f}")
    print(f"  Unique Dependencies: {metrics.get('total_dependencies', 0)}")
    
    # Display summary
    print(f"\n📝 Summary:")
    print(f"  {result.get('summary', '')}")
    
    # Display insights
    insights = result.get("insights", [])
    if insights:
        print(f"\n💡 Insights:")
        for insight in insights:
            print(f"  • {insight}")


def query_repository_code():
    """Example of querying repository with natural language."""
    print("\n" + "=" * 60)
    print("Example 2: Query Repository Code")
    print("=" * 60)
    
    queries = [
        "Where is the DataDog server implementation?",
        "Show me the authentication logic",
        "What configuration files exist?"
    ]
    
    for query in queries:
        print(f"\n🔍 Query: {query}")
        print("-" * 60)
        
        result = repo_mapper.query_repository(query)
        
        print(f"  Repository: {result.get('repository', 'N/A')}")
        
        query_results = result.get("results", {})
        context = query_results.get("context_summary", "")
        print(f"  Context: {context}")
        
        # Show primary results
        primary_results = query_results.get("primary_results", [])
        if primary_results:
            print(f"\n  Top Results:")
            for i, res in enumerate(primary_results[:3], 1):
                content = res.get("content", "")[:100]
                score = res.get("score", 0)
                print(f"    {i}. [{score:.2f}] {content}...")


def get_file_details():
    """Example of getting details about specific files."""
    print("\n" + "=" * 60)
    print("Example 3: Get File Details")
    print("=" * 60)
    
    # First analyze the repo
    repo_path = Path(__file__).parent.parent
    repo_mapper.analyze_repository(str(repo_path))
    
    # Get details for specific files
    files_to_check = [
        "mcp_servers/datadog_server.py",
        "agents/intelligence_agent.py",
        "rag/embeddings.py"
    ]
    
    for file_path in files_to_check:
        print(f"\n📄 File: {file_path}")
        print("-" * 60)
        
        info = repo_mapper.get_file_info(file_path)
        
        functions = info.get("functions", [])
        classes = info.get("classes", [])
        dependencies = info.get("dependencies", [])
        
        if classes:
            print(f"  Classes ({len(classes)}):")
            for cls in classes[:3]:
                print(f"    • {cls.get('name')} (line {cls.get('line')})")
                methods = cls.get("methods", [])
                if methods:
                    print(f"      Methods: {', '.join(methods[:5])}")
        
        if functions:
            print(f"\n  Functions ({len(functions)}):")
            for func in functions[:5]:
                args = ', '.join(func.get("args", []))
                print(f"    • {func.get('name')}({args}) at line {func.get('line')}")
        
        if dependencies:
            print(f"\n  Dependencies ({len(dependencies)}):")
            for dep in dependencies[:5]:
                print(f"    • {dep}")


def export_analysis():
    """Example of exporting analysis results."""
    print("\n" + "=" * 60)
    print("Example 4: Export Analysis")
    print("=" * 60)
    
    # Analyze repository
    repo_path = Path(__file__).parent.parent
    repo_mapper.analyze_repository(str(repo_path))
    
    # Export to JSON
    output_path = repo_path / "data" / "repo_analysis.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    print(f"\n💾 Exporting analysis to: {output_path}")
    
    success = repo_mapper.export_analysis(str(output_path))
    
    if success:
        print(f"✅ Analysis exported successfully!")
        print(f"   File size: {output_path.stat().st_size / 1024:.2f} KB")
    else:
        print(f"❌ Failed to export analysis")


def demonstrate_statistics():
    """Demonstrate repository statistics."""
    print("\n" + "=" * 60)
    print("Example 5: Repository Statistics")
    print("=" * 60)
    
    # Analyze repository first
    repo_path = Path(__file__).parent.parent
    result = repo_mapper.analyze_repository(str(repo_path))
    
    metrics = result.get("metrics", {})
    
    print("\n📊 Detailed Statistics:\n")
    
    # Code organization
    print("Code Organization:")
    print(f"  • {metrics.get('total_python_files', 0)} Python files")
    print(f"  • {metrics.get('files_with_classes', 0)} files contain classes")
    print(f"  • {metrics.get('avg_functions_per_file', 0):.1f} average functions per file")
    
    # Code complexity
    total_functions = metrics.get('total_functions', 1)
    total_classes = metrics.get('total_classes', 0)
    if total_functions > 0:
        print(f"\nCode Complexity:")
        print(f"  • Function to class ratio: {total_functions / max(total_classes, 1):.1f}:1")
        print(f"  • Total callable units: {total_functions + total_classes}")
    
    # Dependencies
    print(f"\nDependency Analysis:")
    print(f"  • {metrics.get('total_dependencies', 0)} unique dependencies identified")


def main():
    """Run all examples."""
    print("\n🚀 Repository Mapping Examples")
    print("Analyzing Intelligence Suite codebase\n")
    
    try:
        # Run examples
        analyze_current_repository()
        query_repository_code()
        get_file_details()
        export_analysis()
        demonstrate_statistics()
        
        print("\n✅ All examples completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
