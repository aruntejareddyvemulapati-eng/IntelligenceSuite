"""Tests for Repository Mapper."""

import pytest
import tempfile
import os
from pathlib import Path
from agents.repo_mapper import RepoMapper


@pytest.fixture
def temp_repo():
    """Create a temporary repository for testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create some Python files
        test_file = Path(tmpdir) / "test_module.py"
        test_file.write_text("""
def hello_world():
    '''Say hello.'''
    return "Hello, World!"

class TestClass:
    '''A test class.'''
    
    def method_one(self):
        pass
    
    def method_two(self):
        pass
""")
        
        # Create a subdirectory
        subdir = Path(tmpdir) / "subdir"
        subdir.mkdir()
        
        another_file = subdir / "another.py"
        another_file.write_text("""
import os
import sys

def another_function(x, y):
    return x + y
""")
        
        yield tmpdir


def test_repo_mapper_initialization():
    """Test RepoMapper initialization."""
    mapper = RepoMapper()
    assert mapper.repo_path is None
    
    mapper_with_path = RepoMapper("/some/path")
    assert mapper_with_path.repo_path == "/some/path"


def test_analyze_repository(temp_repo):
    """Test repository analysis."""
    mapper = RepoMapper()
    result = mapper.analyze_repository(temp_repo)
    
    assert "error" not in result
    assert "file_structure" in result
    assert "metrics" in result
    assert "summary" in result
    assert "insights" in result


def test_file_structure_scanning(temp_repo):
    """Test file structure scanning."""
    mapper = RepoMapper()
    mapper.analyze_repository(temp_repo)
    
    file_structure = mapper.file_structure
    assert file_structure["total_files"] >= 2
    assert ".py" in file_structure["file_types"]
    assert file_structure["file_types"][".py"] >= 2


def test_python_file_analysis(temp_repo):
    """Test Python file analysis."""
    mapper = RepoMapper()
    mapper.analyze_repository(temp_repo)
    
    # Check functions were found
    assert len(mapper.functions) > 0
    
    # Check classes were found
    assert len(mapper.classes) > 0
    
    # Check dependencies were found
    assert len(mapper.dependencies) > 0


def test_metrics_calculation(temp_repo):
    """Test metrics calculation."""
    mapper = RepoMapper()
    mapper.analyze_repository(temp_repo)
    
    metrics = mapper.metrics
    assert metrics["total_functions"] > 0
    assert metrics["total_classes"] > 0
    assert metrics["total_python_files"] > 0


def test_get_file_info(temp_repo):
    """Test getting file information."""
    mapper = RepoMapper()
    mapper.analyze_repository(temp_repo)
    
    # Get info for a file that should exist
    info = mapper.get_file_info("test_module.py")
    
    assert "functions" in info
    assert "classes" in info
    assert "dependencies" in info


def test_query_repository(temp_repo):
    """Test querying repository."""
    mapper = RepoMapper(temp_repo)
    mapper.analyze_repository()
    
    result = mapper.query_repository("Where is the hello function?")
    
    assert "query" in result
    assert "results" in result
    assert result["query"] == "Where is the hello function?"


def test_export_analysis(temp_repo):
    """Test exporting analysis."""
    mapper = RepoMapper()
    mapper.analyze_repository(temp_repo)
    
    output_path = Path(temp_repo) / "analysis.json"
    success = mapper.export_analysis(str(output_path))
    
    assert success is True
    assert output_path.exists()
    
    # Check file has content
    assert output_path.stat().st_size > 0


def test_summary_generation(temp_repo):
    """Test summary generation."""
    mapper = RepoMapper()
    result = mapper.analyze_repository(temp_repo)
    
    summary = result["summary"]
    assert isinstance(summary, str)
    assert len(summary) > 0
    assert "files" in summary.lower()


def test_insights_generation(temp_repo):
    """Test insights generation."""
    mapper = RepoMapper()
    result = mapper.analyze_repository(temp_repo)
    
    insights = result["insights"]
    assert isinstance(insights, list)
    assert len(insights) > 0


def test_nonexistent_repo():
    """Test handling of nonexistent repository."""
    mapper = RepoMapper()
    result = mapper.analyze_repository("/nonexistent/path")
    
    assert "error" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
