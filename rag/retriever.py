"""Context retriever for RAG system."""

from typing import List, Dict, Any, Optional
from rag.vector_store import vector_store
from rag.embeddings import embedding_generator
from utils.logger import get_logger

logger = get_logger(__name__)


class ContextRetriever:
    """
    Retrieve relevant context for queries using RAG.
    
    Combines semantic search with metadata filtering and ranking.
    """
    
    def __init__(
        self,
        vector_store_instance: Optional[Any] = None,
        top_k: int = 5,
        similarity_threshold: float = 0.7
    ):
        """
        Initialize the context retriever.
        
        Args:
            vector_store_instance: Vector store instance
            top_k: Number of top results to retrieve
            similarity_threshold: Minimum similarity score
        """
        self.vector_store = vector_store_instance or vector_store
        self.top_k = top_k
        self.similarity_threshold = similarity_threshold
        
        logger.info("Context retriever initialized")
    
    def retrieve(
        self,
        query: str,
        filters: Optional[Dict[str, Any]] = None,
        top_k: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant context for a query.
        
        Args:
            query: Query text
            filters: Optional metadata filters
            top_k: Number of results (overrides default)
            
        Returns:
            List of relevant documents with metadata
        """
        k = top_k or self.top_k
        
        logger.info(f"Retrieving context for query: {query[:50]}...")
        
        # Query vector store
        results = self.vector_store.query(
            query_text=query,
            n_results=k,
            where=filters
        )
        
        # Format results
        formatted_results = self._format_results(results)
        
        # Filter by similarity threshold
        filtered_results = [
            r for r in formatted_results
            if r.get("score", 0) >= self.similarity_threshold
        ]
        
        logger.info(f"Retrieved {len(filtered_results)} relevant documents")
        return filtered_results
    
    def retrieve_with_context(
        self,
        query: str,
        context_window: int = 3,
        filters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Retrieve context with additional surrounding information.
        
        Args:
            query: Query text
            context_window: Number of surrounding documents to include
            filters: Optional metadata filters
            
        Returns:
            Enhanced context with additional information
        """
        # Get primary results
        results = self.retrieve(query, filters)
        
        # Add context summary
        context_summary = self._generate_context_summary(results)
        
        return {
            "query": query,
            "primary_results": results[:self.top_k],
            "context_summary": context_summary,
            "total_results": len(results),
            "metadata": {
                "retrieval_method": "semantic_search",
                "similarity_threshold": self.similarity_threshold
            }
        }
    
    def hybrid_retrieve(
        self,
        query: str,
        keywords: Optional[List[str]] = None,
        top_k: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        Perform hybrid retrieval combining semantic and keyword search.
        
        Args:
            query: Query text
            keywords: Optional keywords for filtering
            top_k: Number of results
            
        Returns:
            Hybrid search results
        """
        # Semantic search
        semantic_results = self.retrieve(query, top_k=top_k)
        
        # If keywords provided, boost matching results
        if keywords:
            semantic_results = self._boost_keyword_matches(
                semantic_results,
                keywords
            )
        
        # Re-rank by combined score
        ranked_results = sorted(
            semantic_results,
            key=lambda x: x.get("score", 0),
            reverse=True
        )
        
        logger.info(f"Hybrid retrieval returned {len(ranked_results)} results")
        return ranked_results
    
    def _format_results(self, raw_results: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Format raw results from vector store."""
        documents = raw_results.get("documents", [[]])[0]
        metadatas = raw_results.get("metadatas", [[]])[0]
        distances = raw_results.get("distances", [[]])[0]
        ids = raw_results.get("ids", [[]])[0]
        
        formatted = []
        for i in range(len(documents)):
            # Convert distance to similarity score (lower distance = higher similarity)
            similarity = 1.0 / (1.0 + distances[i]) if distances else 0.8
            
            formatted.append({
                "id": ids[i] if ids else f"result_{i}",
                "content": documents[i],
                "metadata": metadatas[i] if metadatas else {},
                "score": similarity,
                "rank": i + 1
            })
        
        return formatted
    
    def _generate_context_summary(self, results: List[Dict[str, Any]]) -> str:
        """Generate a summary of retrieved context."""
        if not results:
            return "No relevant context found."
        
        # Extract key information
        sources = set()
        types = set()
        
        for result in results:
            metadata = result.get("metadata", {})
            if "source" in metadata:
                sources.add(metadata["source"])
            if "type" in metadata:
                types.add(metadata["type"])
        
        summary_parts = [
            f"Found {len(results)} relevant documents"
        ]
        
        if sources:
            summary_parts.append(f"from sources: {', '.join(sources)}")
        
        if types:
            summary_parts.append(f"of types: {', '.join(types)}")
        
        return " ".join(summary_parts) + "."
    
    def _boost_keyword_matches(
        self,
        results: List[Dict[str, Any]],
        keywords: List[str]
    ) -> List[Dict[str, Any]]:
        """Boost scores for results matching keywords."""
        boost_factor = 0.1
        
        for result in results:
            content = result.get("content", "").lower()
            matches = sum(1 for keyword in keywords if keyword.lower() in content)
            
            if matches > 0:
                result["score"] = min(1.0, result.get("score", 0) + (matches * boost_factor))
                result["keyword_matches"] = matches
        
        return results
    
    def add_knowledge(
        self,
        documents: List[str],
        metadatas: Optional[List[Dict[str, Any]]] = None
    ) -> bool:
        """
        Add documents to the knowledge base.
        
        Args:
            documents: List of documents to add
            metadatas: Optional metadata for each document
            
        Returns:
            Success status
        """
        logger.info(f"Adding {len(documents)} documents to knowledge base")
        return self.vector_store.add_documents(documents, metadatas)


# Singleton instance
context_retriever = ContextRetriever()
