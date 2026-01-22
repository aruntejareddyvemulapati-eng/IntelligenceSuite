"""Main intelligence agent orchestrator."""

from typing import Dict, Any, List, Optional
from enum import Enum

from mcp_servers.datadog_server import datadog_server
from mcp_servers.postman_server import postman_server
from agents.repo_mapper import repo_mapper
from rag.retriever import context_retriever
from utils.logger import get_logger

logger = get_logger(__name__)


class QueryType(Enum):
    """Types of queries the intelligence agent can handle."""
    MONITORING = "monitoring"
    API_TESTING = "api_testing"
    CODE_ANALYSIS = "code_analysis"
    GENERAL = "general"
    MULTI_DOMAIN = "multi_domain"


class IntelligenceAgent:
    """
    Main orchestrator agent for the Intelligence Suite.
    
    Routes queries to appropriate MCP servers and agents, combines results,
    and provides unified intelligent responses.
    """
    
    def __init__(self):
        """Initialize the intelligence agent."""
        self.datadog = datadog_server
        self.postman = postman_server
        self.repo_mapper = repo_mapper
        self.retriever = context_retriever
        
        self.query_history: List[Dict[str, Any]] = []
        
        logger.info("Intelligence Agent initialized")
    
    async def process_query(
        self,
        query: str,
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Process a natural language query.
        
        Args:
            query: Natural language query
            context: Optional context information
            
        Returns:
            Processed response
        """
        logger.info(f"Processing query: {query[:100]}...")
        
        try:
            # Classify query type
            query_type = self._classify_query(query)
            logger.info(f"Query classified as: {query_type.value}")
            
            # Route to appropriate handler
            if query_type == QueryType.MONITORING:
                response = await self._handle_monitoring_query(query, context)
            elif query_type == QueryType.API_TESTING:
                response = await self._handle_api_testing_query(query, context)
            elif query_type == QueryType.CODE_ANALYSIS:
                response = await self._handle_code_analysis_query(query, context)
            elif query_type == QueryType.MULTI_DOMAIN:
                response = await self._handle_multi_domain_query(query, context)
            else:
                response = await self._handle_general_query(query, context)
            
            # Add to history
            self._add_to_history(query, response, query_type)
            
            # Enhance with retrieved context
            response = self._enhance_with_context(query, response)
            
            return response
            
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            return {
                "error": True,
                "message": str(e),
                "query": query
            }
    
    def _classify_query(self, query: str) -> QueryType:
        """
        Classify the type of query.
        
        Args:
            query: Query text
            
        Returns:
            Query type classification
        """
        query_lower = query.lower()
        
        # Check for monitoring keywords
        monitoring_keywords = [
            "datadog", "monitor", "metric", "cpu", "memory",
            "alert", "log", "trace", "performance"
        ]
        monitoring_score = sum(
            1 for keyword in monitoring_keywords if keyword in query_lower
        )
        
        # Check for API testing keywords
        api_keywords = [
            "postman", "api", "collection", "test", "endpoint",
            "request", "response", "http"
        ]
        api_score = sum(
            1 for keyword in api_keywords if keyword in query_lower
        )
        
        # Check for code analysis keywords
        code_keywords = [
            "repository", "repo", "code", "function", "class",
            "file", "dependency", "structure"
        ]
        code_score = sum(
            1 for keyword in code_keywords if keyword in query_lower
        )
        
        # Determine type based on scores
        scores = {
            QueryType.MONITORING: monitoring_score,
            QueryType.API_TESTING: api_score,
            QueryType.CODE_ANALYSIS: code_score
        }
        
        max_score = max(scores.values())
        
        if max_score == 0:
            return QueryType.GENERAL
        
        # Check if multiple domains are involved
        high_scores = [qtype for qtype, score in scores.items() if score >= max_score - 1 and score > 0]
        if len(high_scores) > 1:
            return QueryType.MULTI_DOMAIN
        
        # Return type with highest score
        return max(scores, key=scores.get)
    
    async def _handle_monitoring_query(
        self,
        query: str,
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Handle monitoring-related queries via DataDog server."""
        logger.info("Routing to DataDog server")
        response = await self.datadog.handle_query(query, context)
        
        return {
            "query_type": "monitoring",
            "source": "datadog",
            "response": response,
            "summary": self._generate_monitoring_summary(response)
        }
    
    async def _handle_api_testing_query(
        self,
        query: str,
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Handle API testing queries via Postman server."""
        logger.info("Routing to Postman server")
        response = await self.postman.handle_query(query, context)
        
        return {
            "query_type": "api_testing",
            "source": "postman",
            "response": response,
            "summary": self._generate_api_testing_summary(response)
        }
    
    async def _handle_code_analysis_query(
        self,
        query: str,
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Handle code analysis queries via repository mapper."""
        logger.info("Routing to repository mapper")
        
        # Check if we need to analyze first
        repo_path = context.get("repo_path") if context else None
        
        if repo_path:
            analysis = self.repo_mapper.analyze_repository(repo_path)
            query_result = self.repo_mapper.query_repository(query)
            
            return {
                "query_type": "code_analysis",
                "source": "repo_mapper",
                "response": query_result,
                "analysis": analysis,
                "summary": analysis.get("summary", "")
            }
        else:
            # Just query existing knowledge
            query_result = self.repo_mapper.query_repository(query)
            
            return {
                "query_type": "code_analysis",
                "source": "repo_mapper",
                "response": query_result,
                "summary": "Repository query completed"
            }
    
    async def _handle_multi_domain_query(
        self,
        query: str,
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Handle queries spanning multiple domains."""
        logger.info("Handling multi-domain query")
        
        responses = {}
        
        # Query all relevant services
        if "monitor" in query.lower() or "datadog" in query.lower():
            responses["monitoring"] = await self.datadog.handle_query(query, context)
        
        if "api" in query.lower() or "postman" in query.lower():
            responses["api_testing"] = await self.postman.handle_query(query, context)
        
        if "code" in query.lower() or "repo" in query.lower():
            responses["code_analysis"] = self.repo_mapper.query_repository(query)
        
        # Combine insights
        combined_summary = self._combine_multi_domain_responses(responses)
        
        return {
            "query_type": "multi_domain",
            "sources": list(responses.keys()),
            "responses": responses,
            "summary": combined_summary
        }
    
    async def _handle_general_query(
        self,
        query: str,
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Handle general queries."""
        logger.info("Handling general query")
        
        # Try to retrieve relevant context
        retrieved_context = self.retriever.retrieve_with_context(query)
        
        return {
            "query_type": "general",
            "query": query,
            "context": retrieved_context,
            "suggestions": self._generate_suggestions(),
            "summary": "General query processed. Consider being more specific about monitoring, API testing, or code analysis."
        }
    
    def _enhance_with_context(
        self,
        query: str,
        response: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Enhance response with additional context from RAG."""
        # Retrieve relevant context
        context_results = self.retriever.retrieve(query, top_k=3)
        
        if context_results:
            response["additional_context"] = {
                "retrieved_documents": len(context_results),
                "relevant_info": [
                    {
                        "content": r.get("content", "")[:200],
                        "score": r.get("score", 0),
                        "source": r.get("metadata", {}).get("source", "unknown")
                    }
                    for r in context_results[:3]
                ]
            }
        
        return response
    
    def _generate_monitoring_summary(self, response: Dict[str, Any]) -> str:
        """Generate summary for monitoring responses."""
        if response.get("success"):
            data = response.get("data", {})
            if isinstance(data, dict):
                if "series" in data:
                    return "Retrieved monitoring metrics successfully"
                elif "data" in data:
                    return f"Found {len(data.get('data', []))} log entries"
                elif isinstance(data, list):
                    return f"Retrieved {len(data)} monitor configurations"
        
        return "Monitoring query processed"
    
    def _generate_api_testing_summary(self, response: Dict[str, Any]) -> str:
        """Generate summary for API testing responses."""
        if response.get("success"):
            data = response.get("data", {})
            if "total_collections" in data:
                return f"Found {data['total_collections']} API collections"
            elif "run_id" in data:
                verdict = data.get("verdict", "completed")
                return f"Test run {verdict}"
            elif "total_environments" in data:
                return f"Retrieved {data['total_environments']} environments"
        
        return "API testing query processed"
    
    def _combine_multi_domain_responses(self, responses: Dict[str, Any]) -> str:
        """Combine insights from multiple domains."""
        summaries = []
        
        for domain, response in responses.items():
            if isinstance(response, dict):
                if response.get("success"):
                    summaries.append(f"{domain}: Success")
                elif "summary" in response:
                    summaries.append(f"{domain}: {response['summary']}")
        
        return " | ".join(summaries) if summaries else "Multi-domain query processed"
    
    def _generate_suggestions(self) -> List[str]:
        """Generate query suggestions."""
        return [
            "Try: 'Show me CPU usage for the last hour' (Monitoring)",
            "Try: 'List all Postman collections' (API Testing)",
            "Try: 'Analyze the repository structure' (Code Analysis)"
        ]
    
    def _add_to_history(
        self,
        query: str,
        response: Dict[str, Any],
        query_type: QueryType
    ):
        """Add query to history."""
        self.query_history.append({
            "query": query,
            "type": query_type.value,
            "timestamp": self._get_timestamp(),
            "success": not response.get("error", False)
        })
        
        # Keep only last 100 queries
        if len(self.query_history) > 100:
            self.query_history = self.query_history[-100:]
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get agent statistics.
        
        Returns:
            Statistics about agent usage
        """
        total_queries = len(self.query_history)
        
        if total_queries == 0:
            return {
                "total_queries": 0,
                "message": "No queries processed yet"
            }
        
        # Count by type
        type_counts = {}
        for entry in self.query_history:
            qtype = entry.get("type", "unknown")
            type_counts[qtype] = type_counts.get(qtype, 0) + 1
        
        # Count successes
        successful = sum(1 for entry in self.query_history if entry.get("success"))
        
        return {
            "total_queries": total_queries,
            "successful_queries": successful,
            "success_rate": f"{(successful / total_queries * 100):.1f}%",
            "queries_by_type": type_counts,
            "datadog_requests": self.datadog.request_count,
            "postman_requests": self.postman.request_count
        }
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()
    
    async def get_health_status(self) -> Dict[str, Any]:
        """
        Get health status of all components.
        
        Returns:
            Health status
        """
        return {
            "agent": "healthy",
            "datadog_server": await self.datadog.health_check(),
            "postman_server": await self.postman.health_check(),
            "statistics": self.get_statistics()
        }


# Singleton instance
intelligence_agent = IntelligenceAgent()
