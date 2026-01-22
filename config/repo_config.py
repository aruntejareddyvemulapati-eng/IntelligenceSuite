"""Repository analysis configuration settings."""

from pydantic_settings import BaseSettings
from typing import List


class RepoConfig(BaseSettings):
    """Repository analysis configuration."""
    
    # Analysis settings
    cache_dir: str = "./data/repo_cache"
    max_file_size_kb: int = 500
    supported_languages: List[str] = [
        "python", "javascript", "typescript", "go", "java",
        "rust", "ruby", "php", "c", "cpp", "csharp"
    ]
    
    # File patterns to include
    include_patterns: List[str] = [
        "*.py", "*.js", "*.ts", "*.go", "*.java",
        "*.rs", "*.rb", "*.php", "*.c", "*.cpp",
        "*.h", "*.hpp", "*.cs", "*.md", "*.json",
        "*.yaml", "*.yml", "*.toml"
    ]
    
    # Directories to exclude
    exclude_dirs: List[str] = [
        "node_modules", "venv", "env", ".git",
        "__pycache__", "dist", "build", ".cache",
        "target", "bin", "obj"
    ]
    
    # Analysis thresholds
    complexity_threshold: int = 10
    min_documentation_ratio: float = 0.3
    
    # Embedding settings
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    chunk_size: int = 500
    chunk_overlap: int = 50
    
    class Config:
        env_prefix = "REPO_"
        case_sensitive = False


# Singleton instance
repo_config = RepoConfig()
