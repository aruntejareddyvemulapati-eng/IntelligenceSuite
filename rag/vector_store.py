"""Vector store for RAG system using ChromaDB."""

from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings
from pathlib import Path
from rag.embeddings import embedding_generator
from utils.logger import get_logger

logger = get_logger(__name__)


class VectorStore:
    """
    Vector database for storing and retrieving embeddings.
    
    Uses ChromaDB for efficient similarity search.
    """
    
    def __init__(
        self,
        collection_name: str = "intelligence_suite",
        persist_directory: str = "./data/chroma_db"
    ):
        """
        Initialize the vector store.
        
        Args:
            collection_name: Name of the collection
            persist_directory: Directory to persist the database
        """
        self.collection_name = collection_name
        self.persist_directory = persist_directory
        
        # Create directory if it doesn't exist
        Path(persist_directory).mkdir(parents=True, exist_ok=True)
        
        # Initialize ChromaDB client
        self.client = None
        self.collection = None
        self._initialize_store()
        
        logger.info(f"Vector store initialized: {collection_name}")
    
    def _initialize_store(self):
        """Initialize the ChromaDB client and collection."""
        try:
            self.client = chromadb.PersistentClient(
                path=self.persist_directory,
                settings=Settings(
                    anonymized_telemetry=False,
                    allow_reset=True
                )
            )
            
            # Get or create collection
            self.collection = self.client.get_or_create_collection(
                name=self.collection_name,
                metadata={"description": "Intelligence Suite knowledge base"}
            )
            
            logger.info("ChromaDB initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize ChromaDB: {e}")
            # For demo purposes, continue without real ChromaDB
            self.client = None
            self.collection = None
    
    def add_documents(
        self,
        documents: List[str],
        metadatas: Optional[List[Dict[str, Any]]] = None,
        ids: Optional[List[str]] = None
    ) -> bool:
        """
        Add documents to the vector store.
        
        Args:
            documents: List of text documents
            metadatas: Optional metadata for each document
            ids: Optional IDs for each document
            
        Returns:
            Success status
        """
        if not documents:
            logger.warning("No documents to add")
            return False
        
        # Generate IDs if not provided
        if ids is None:
            ids = [f"doc_{i}" for i in range(len(documents))]
        
        # Generate embeddings
        embeddings = embedding_generator.generate_embeddings(documents)
        
        try:
            if self.collection is not None:
                # Add to ChromaDB
                self.collection.add(
                    documents=documents,
                    embeddings=embeddings.tolist(),
                    metadatas=metadatas,
                    ids=ids
                )
                logger.info(f"Added {len(documents)} documents to vector store")
                return True
            else:
                # Simulated mode
                logger.info(f"Simulated: Would add {len(documents)} documents")
                return True
        except Exception as e:
            logger.error(f"Error adding documents: {e}")
            return False
    
    def query(
        self,
        query_text: str,
        n_results: int = 5,
        where: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Query the vector store for similar documents.
        
        Args:
            query_text: Query text
            n_results: Number of results to return
            where: Optional metadata filter
            
        Returns:
            Query results with documents and distances
        """
        # Generate query embedding
        query_embedding = embedding_generator.generate_embedding(query_text)
        
        try:
            if self.collection is not None:
                # Query ChromaDB
                results = self.collection.query(
                    query_embeddings=[query_embedding.tolist()],
                    n_results=n_results,
                    where=where
                )
                
                logger.info(f"Query returned {len(results.get('documents', [[]])[0])} results")
                return results
            else:
                # Simulated results
                return self._simulate_query_results(query_text, n_results)
        except Exception as e:
            logger.error(f"Error querying vector store: {e}")
            return self._simulate_query_results(query_text, n_results)
    
    def _simulate_query_results(self, query_text: str, n_results: int) -> Dict[str, Any]:
        """Simulate query results for demo purposes."""
        simulated_docs = [
            "Repository contains authentication logic in src/auth/",
            "API endpoints are defined in controllers/api.py",
            "Database models are in models/ directory",
            "Configuration files are in config/ folder",
            "Tests are located in tests/ directory"
        ]
        
        return {
            "documents": [simulated_docs[:n_results]],
            "metadatas": [[{"source": "repo", "type": "code"}] * n_results],
            "distances": [[0.1 * i for i in range(n_results)]],
            "ids": [[f"doc_{i}" for i in range(n_results)]]
        }
    
    def delete_collection(self) -> bool:
        """
        Delete the entire collection.
        
        Returns:
            Success status
        """
        try:
            if self.client is not None:
                self.client.delete_collection(name=self.collection_name)
                logger.info(f"Deleted collection: {self.collection_name}")
                return True
            return True
        except Exception as e:
            logger.error(f"Error deleting collection: {e}")
            return False
    
    def get_collection_stats(self) -> Dict[str, Any]:
        """
        Get statistics about the collection.
        
        Returns:
            Collection statistics
        """
        try:
            if self.collection is not None:
                count = self.collection.count()
                return {
                    "name": self.collection_name,
                    "document_count": count,
                    "persist_directory": self.persist_directory
                }
            else:
                return {
                    "name": self.collection_name,
                    "document_count": 0,
                    "mode": "simulated"
                }
        except Exception as e:
            logger.error(f"Error getting stats: {e}")
            return {"error": str(e)}


# Singleton instance
vector_store = VectorStore()
