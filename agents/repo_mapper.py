"""Repository mapping agent for code analysis."""

import os
import json
from typing import Dict, Any, List, Optional, Set
from pathlib import Path
from datetime import datetime
import ast
from collections import defaultdict

from config.repo_config import repo_config
from rag.retriever import context_retriever
from utils.logger import get_logger

logger = get_logger(__name__)


class RepoMapper:
    """
    Agent for mapping and analyzing repository structure.
    
    Provides intelligent code navigation, dependency analysis, and knowledge extraction.
    """
    
    def __init__(self, repo_path: Optional[str] = None):
        """
        Initialize the repository mapper.
        
        Args:
            repo_path: Path to repository to analyze
        """
        self.repo_path = repo_path
        self.config = repo_config
        self.retriever = context_retriever
        
        # Analysis results cache
        self.file_structure: Dict[str, Any] = {}
        self.dependencies: Dict[str, List[str]] = defaultdict(list)
        self.functions: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self.classes: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self.metrics: Dict[str, Any] = {}
        
        logger.info(f"Repository mapper initialized for: {repo_path or 'not set'}")
    
    def analyze_repository(self, repo_path: Optional[str] = None) -> Dict[str, Any]:
        """
        Perform comprehensive repository analysis.
        
        Args:
            repo_path: Path to repository (overrides initialization path)
            
        Returns:
            Complete analysis results
        """
        path = repo_path or self.repo_path
        
        if not path:
            return {"error": "No repository path provided"}
        
        if not os.path.exists(path):
            return {"error": f"Repository path does not exist: {path}"}
        
        logger.info(f"Starting repository analysis: {path}")
        
        start_time = datetime.now()
        
        # Perform analysis steps
        self._scan_file_structure(path)
        self._analyze_python_files(path)
        self._calculate_metrics()
        self._build_knowledge_base()
        
        analysis_time = (datetime.now() - start_time).total_seconds()
        
        results = {
            "repository_path": path,
            "analysis_time_seconds": analysis_time,
            "file_structure": self.file_structure,
            "metrics": self.metrics,
            "summary": self._generate_summary(),
            "insights": self._generate_insights(),
            "timestamp": datetime.now().isoformat()
        }
        
        logger.info(f"Repository analysis completed in {analysis_time:.2f}s")
        return results
    
    def _scan_file_structure(self, path: str):
        """Scan and catalog file structure."""
        logger.info("Scanning file structure...")
        
        file_types = defaultdict(int)
        total_size = 0
        file_list = []
        
        for root, dirs, files in os.walk(path):
            # Skip excluded directories
            dirs[:] = [d for d in dirs if d not in self.config.exclude_dirs]
            
            for file in files:
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, path)
                
                # Get file info
                try:
                    size = os.path.getsize(file_path)
                    ext = os.path.splitext(file)[1]
                    
                    file_types[ext] += 1
                    total_size += size
                    
                    file_list.append({
                        "path": rel_path,
                        "size": size,
                        "extension": ext
                    })
                except Exception as e:
                    logger.warning(f"Error processing {file_path}: {e}")
        
        self.file_structure = {
            "total_files": len(file_list),
            "total_size_bytes": total_size,
            "file_types": dict(file_types),
            "files": file_list[:100]  # Limit for brevity
        }
        
        logger.info(f"Scanned {len(file_list)} files")
    
    def _analyze_python_files(self, path: str):
        """Analyze Python source files."""
        logger.info("Analyzing Python files...")
        
        python_files = []
        
        for root, dirs, files in os.walk(path):
            dirs[:] = [d for d in dirs if d not in self.config.exclude_dirs]
            
            for file in files:
                if file.endswith('.py'):
                    file_path = os.path.join(root, file)
                    python_files.append(file_path)
        
        # Analyze each Python file
        for file_path in python_files[:50]:  # Limit for performance
            try:
                self._analyze_python_file(file_path, path)
            except Exception as e:
                logger.warning(f"Error analyzing {file_path}: {e}")
        
        logger.info(f"Analyzed {len(python_files)} Python files")
    
    def _analyze_python_file(self, file_path: str, repo_root: str):
        """Analyze a single Python file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Parse AST
            tree = ast.parse(content)
            rel_path = os.path.relpath(file_path, repo_root)
            
            # Extract functions
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    self.functions[rel_path].append({
                        "name": node.name,
                        "line": node.lineno,
                        "args": [arg.arg for arg in node.args.args],
                        "docstring": ast.get_docstring(node)
                    })
                
                elif isinstance(node, ast.ClassDef):
                    methods = [
                        n.name for n in node.body
                        if isinstance(n, ast.FunctionDef)
                    ]
                    self.classes[rel_path].append({
                        "name": node.name,
                        "line": node.lineno,
                        "methods": methods,
                        "docstring": ast.get_docstring(node)
                    })
                
                # Extract imports for dependencies
                elif isinstance(node, (ast.Import, ast.ImportFrom)):
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            self.dependencies[rel_path].append(alias.name)
                    elif isinstance(node, ast.ImportFrom):
                        if node.module:
                            self.dependencies[rel_path].append(node.module)
        
        except Exception as e:
            logger.debug(f"Could not parse {file_path}: {e}")
    
    def _calculate_metrics(self):
        """Calculate repository metrics."""
        logger.info("Calculating metrics...")
        
        total_functions = sum(len(funcs) for funcs in self.functions.values())
        total_classes = sum(len(classes) for classes in self.classes.values())
        
        # Calculate complexity (simplified)
        avg_functions_per_file = (
            total_functions / len(self.functions) if self.functions else 0
        )
        
        self.metrics = {
            "total_functions": total_functions,
            "total_classes": total_classes,
            "total_python_files": len(self.functions),
            "avg_functions_per_file": round(avg_functions_per_file, 2),
            "files_with_classes": len([f for f in self.classes if self.classes[f]]),
            "total_dependencies": len(set(
                dep for deps in self.dependencies.values() for dep in deps
            ))
        }
    
    def _build_knowledge_base(self):
        """Build knowledge base from repository analysis."""
        logger.info("Building knowledge base...")
        
        documents = []
        metadatas = []
        
        # Add file structure info
        for file_info in self.file_structure.get("files", [])[:50]:
            doc = f"File: {file_info['path']} (Type: {file_info['extension']}, Size: {file_info['size']} bytes)"
            documents.append(doc)
            metadatas.append({
                "source": "file_structure",
                "type": "file",
                "path": file_info['path']
            })
        
        # Add function information
        for file_path, functions in list(self.functions.items())[:20]:
            for func in functions:
                doc = f"Function {func['name']} in {file_path} at line {func['line']}"
                if func.get('docstring'):
                    doc += f": {func['docstring']}"
                documents.append(doc)
                metadatas.append({
                    "source": "code_analysis",
                    "type": "function",
                    "file": file_path,
                    "name": func['name']
                })
        
        # Add class information
        for file_path, classes in list(self.classes.items())[:20]:
            for cls in classes:
                doc = f"Class {cls['name']} in {file_path} with methods: {', '.join(cls['methods'])}"
                if cls.get('docstring'):
                    doc += f": {cls['docstring']}"
                documents.append(doc)
                metadatas.append({
                    "source": "code_analysis",
                    "type": "class",
                    "file": file_path,
                    "name": cls['name']
                })
        
        if documents:
            self.retriever.add_knowledge(documents, metadatas)
            logger.info(f"Added {len(documents)} documents to knowledge base")
    
    def _generate_summary(self) -> str:
        """Generate human-readable summary."""
        summary_parts = [
            f"Repository contains {self.file_structure.get('total_files', 0)} files",
            f"with {self.metrics.get('total_functions', 0)} functions",
            f"and {self.metrics.get('total_classes', 0)} classes"
        ]
        
        return ". ".join(summary_parts) + "."
    
    def _generate_insights(self) -> List[str]:
        """Generate insights about the repository."""
        insights = []
        
        # Check code organization
        if self.metrics.get('avg_functions_per_file', 0) > 15:
            insights.append("Some files have many functions - consider refactoring")
        
        # Check documentation
        documented_functions = sum(
            1 for funcs in self.functions.values()
            for f in funcs if f.get('docstring')
        )
        total_functions = self.metrics.get('total_functions', 1)
        doc_ratio = documented_functions / total_functions if total_functions > 0 else 0
        
        if doc_ratio < 0.3:
            insights.append("Low documentation coverage - consider adding docstrings")
        
        # Check file types
        file_types = self.file_structure.get('file_types', {})
        if '.py' in file_types and file_types['.py'] > 50:
            insights.append("Large Python codebase - good candidate for modularization")
        
        if not insights:
            insights.append("Repository structure looks healthy")
        
        return insights
    
    def query_repository(self, query: str) -> Dict[str, Any]:
        """
        Query repository using natural language.
        
        Args:
            query: Natural language query
            
        Returns:
            Query results with relevant code information
        """
        logger.info(f"Querying repository: {query}")
        
        # Use retriever to find relevant information
        results = self.retriever.retrieve_with_context(
            query,
            filters={"source": "code_analysis"}
        )
        
        return {
            "query": query,
            "results": results,
            "repository": self.repo_path
        }
    
    def get_file_info(self, file_path: str) -> Dict[str, Any]:
        """
        Get detailed information about a specific file.
        
        Args:
            file_path: Path to file
            
        Returns:
            File information
        """
        return {
            "path": file_path,
            "functions": self.functions.get(file_path, []),
            "classes": self.classes.get(file_path, []),
            "dependencies": self.dependencies.get(file_path, [])
        }
    
    def export_analysis(self, output_path: str) -> bool:
        """
        Export analysis results to JSON file.
        
        Args:
            output_path: Path to output file
            
        Returns:
            Success status
        """
        try:
            results = {
                "file_structure": self.file_structure,
                "metrics": self.metrics,
                "functions": dict(self.functions),
                "classes": dict(self.classes),
                "dependencies": dict(self.dependencies)
            }
            
            with open(output_path, 'w') as f:
                json.dump(results, f, indent=2)
            
            logger.info(f"Exported analysis to {output_path}")
            return True
        except Exception as e:
            logger.error(f"Error exporting analysis: {e}")
            return False


# Singleton instance
repo_mapper = RepoMapper()
