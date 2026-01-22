"""Embedding generation for RAG system."""

from typing import List, Union
import numpy as np
from sentence_transformers import SentenceTransformer
from utils.logger import get_logger

logger = get_logger(__name__)


class EmbeddingGenerator:
    """
    Generate embeddings for text using sentence transformers.
    
    Converts text into vector representations for semantic search.
    """
    
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        Initialize the embedding generator.
        
        Args:
            model_name: Name of the sentence transformer model
        """
        self.model_name = model_name
        self.model = None
        self._initialize_model()
        
        logger.info(f"Embedding generator initialized with model: {model_name}")
    
    def _initialize_model(self):
        """Initialize the sentence transformer model."""
        try:
            self.model = SentenceTransformer(self.model_name)
            logger.info("Sentence transformer model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            # Fallback to a simple embedding for demo
            self.model = None
    
    def generate_embedding(self, text: str) -> np.ndarray:
        """
        Generate embedding for a single text.
        
        Args:
            text: Input text
            
        Returns:
            Embedding vector
        """
        if self.model is None:
            # Fallback: simple hash-based embedding for demo
            return self._simple_embedding(text)
        
        try:
            embedding = self.model.encode(text, convert_to_numpy=True)
            return embedding
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            return self._simple_embedding(text)
    
    def generate_embeddings(self, texts: List[str]) -> np.ndarray:
        """
        Generate embeddings for multiple texts.
        
        Args:
            texts: List of input texts
            
        Returns:
            Array of embedding vectors
        """
        if self.model is None:
            # Fallback for demo
            return np.array([self._simple_embedding(text) for text in texts])
        
        try:
            embeddings = self.model.encode(texts, convert_to_numpy=True)
            logger.info(f"Generated embeddings for {len(texts)} texts")
            return embeddings
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            return np.array([self._simple_embedding(text) for text in texts])
    
    def _simple_embedding(self, text: str, dim: int = 384) -> np.ndarray:
        """
        Simple fallback embedding based on text hash.
        
        Args:
            text: Input text
            dim: Embedding dimension
            
        Returns:
            Simple embedding vector
        """
        # Create a deterministic but simple embedding
        np.random.seed(hash(text) % (2**32))
        embedding = np.random.randn(dim)
        # Normalize
        embedding = embedding / np.linalg.norm(embedding)
        return embedding
    
    def get_embedding_dimension(self) -> int:
        """
        Get the dimension of generated embeddings.
        
        Returns:
            Embedding dimension
        """
        if self.model is None:
            return 384
        return self.model.get_sentence_embedding_dimension()
    
    def compute_similarity(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """
        Compute cosine similarity between two embeddings.
        
        Args:
            embedding1: First embedding vector
            embedding2: Second embedding vector
            
        Returns:
            Similarity score (0-1)
        """
        return np.dot(embedding1, embedding2) / (
            np.linalg.norm(embedding1) * np.linalg.norm(embedding2)
        )


# Singleton instance
embedding_generator = EmbeddingGenerator()
