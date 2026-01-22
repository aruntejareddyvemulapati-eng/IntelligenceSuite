"""Postman MCP Server implementation."""

from typing import Dict, Any, List, Optional
import re
from mcp_servers.base_server import BaseServer
from config.postman_config import postman_config
from utils.api_simulator import api_simulator
from utils.logger import get_logger

logger = get_logger(__name__)


class PostmanServer(BaseServer):
    """
    MCP Server for Postman integration.
    
    Provides natural language interface to Postman collections, environments, and API testing.
    """
    
    def __init__(self):
        """Initialize the Postman MCP server."""
        super().__init__(name="Postman", version="1.0.0")
        self.config = postman_config
        self.simulator = api_simulator
        
        logger.info("Postman MCP Server initialized")
    
    def get_capabilities(self) -> List[str]:
        """
        Get Postman server capabilities.
        
        Returns:
            List of capabilities
        """
        return [
            "list_collections",
            "run_collection",
            "list_environments",
            "manage_variables",
            "analyze_test_results",
            "natural_language_query"
        ]
    
    async def handle_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Handle a natural language query for Postman.
        
        Args:
            query: Natural language query
            context: Optional context
            
        Returns:
            Query results
        """
        self.increment_request_count()
        
        try:
            # Parse query intent
            intent = self._parse_query_intent(query)
            logger.info(f"Parsed query intent: {intent}")
            
            # Route to appropriate handler
            if intent == "list_collections":
                return await self._handle_list_collections(query, context)
            elif intent == "run_collection":
                return await self._handle_run_collection(query, context)
            elif intent == "environments":
                return await self._handle_environments(query, context)
            else:
                return await self._handle_general_query(query, context)
                
        except Exception as e:
            return self._format_error(e)
    
    def _parse_query_intent(self, query: str) -> str:
        """
        Parse the intent from a natural language query.
        
        Args:
            query: Natural language query
            
        Returns:
            Intent type
        """
        query_lower = query.lower()
        
        # List collections keywords
        list_keywords = ["list", "show", "display", "get", "what", "collections"]
        if any(keyword in query_lower for keyword in list_keywords) and "collection" in query_lower:
            return "list_collections"
        
        # Run collection keywords
        run_keywords = ["run", "execute", "test", "start"]
        if any(keyword in query_lower for keyword in run_keywords):
            return "run_collection"
        
        # Environment keywords
        env_keywords = ["environment", "env", "variable"]
        if any(keyword in query_lower for keyword in env_keywords):
            return "environments"
        
        return "general"
    
    async def _handle_list_collections(self, query: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Handle listing Postman collections.
        
        Args:
            query: Natural language query
            context: Optional context
            
        Returns:
            Collections list
        """
        logger.info("Fetching Postman collections")
        
        # Get simulated or real data
        if self.config.use_simulated_responses:
            data = self.simulator.simulate_postman_collections()
        else:
            # TODO: Implement real Postman API call
            data = {"error": "Real API not implemented"}
        
        # Format response with summary
        collections = data.get("collections", [])
        summary = {
            "total_collections": len(collections),
            "collections": collections,
            "formatted_list": [
                f"• {c['name']} (ID: {c['id']}, Updated: {c['updatedAt']})"
                for c in collections
            ]
        }
        
        return self._format_success(
            summary,
            f"Retrieved {len(collections)} Postman collections"
        )
    
    async def _handle_run_collection(self, query: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Handle running a Postman collection.
        
        Args:
            query: Natural language query
            context: Optional context
            
        Returns:
            Test run results
        """
        # Extract collection identifier from query
        collection_id = self._extract_collection_id(query, context)
        
        logger.info(f"Running Postman collection: {collection_id}")
        
        # Get simulated or real data
        if self.config.use_simulated_responses:
            data = self.simulator.simulate_postman_collection_run(collection_id)
        else:
            # TODO: Implement real Postman API call
            data = {"error": "Real API not implemented"}
        
        # Format results with analysis
        run_data = data.get("run", {})
        stats = run_data.get("stats", {})
        requests_stats = stats.get("requests", {})
        assertions_stats = stats.get("assertions", {})
        
        analysis = {
            "run_id": run_data.get("id"),
            "status": run_data.get("status"),
            "duration": self._calculate_duration(
                run_data.get("started_at"),
                run_data.get("finished_at")
            ),
            "summary": {
                "total_requests": requests_stats.get("total", 0),
                "failed_requests": requests_stats.get("failed", 0),
                "success_rate": self._calculate_success_rate(requests_stats),
                "total_assertions": assertions_stats.get("total", 0),
                "failed_assertions": assertions_stats.get("failed", 0)
            },
            "executions": run_data.get("executions", [])[:5],  # First 5 for brevity
            "verdict": self._get_verdict(requests_stats, assertions_stats)
        }
        
        return self._format_success(
            analysis,
            f"Collection run completed: {analysis['verdict']}"
        )
    
    async def _handle_environments(self, query: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Handle environment-related queries.
        
        Args:
            query: Natural language query
            context: Optional context
            
        Returns:
            Environments data
        """
        logger.info("Fetching Postman environments")
        
        # Get simulated or real data
        if self.config.use_simulated_responses:
            data = self.simulator.simulate_postman_environments()
        else:
            # TODO: Implement real Postman API call
            data = {"error": "Real API not implemented"}
        
        # Format response
        environments = data.get("environments", [])
        summary = {
            "total_environments": len(environments),
            "environments": environments,
            "formatted_list": [
                f"• {e['name']} (ID: {e['id']})"
                for e in environments
            ]
        }
        
        return self._format_success(
            summary,
            f"Retrieved {len(environments)} environments"
        )
    
    async def _handle_general_query(self, query: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Handle general queries.
        
        Args:
            query: Natural language query
            context: Optional context
            
        Returns:
            General response
        """
        logger.info(f"Handling general query: {query}")
        
        return self._format_success(
            {
                "query": query,
                "suggestion": "Try asking about collections, test runs, or environments",
                "examples": [
                    "List all Postman collections",
                    "Run the authentication tests",
                    "Show me available environments"
                ]
            },
            "General query received"
        )
    
    def _extract_collection_id(self, query: str, context: Optional[Dict[str, Any]]) -> str:
        """Extract collection ID from query or context."""
        # Try to find collection ID in query
        id_match = re.search(r'coll_\w+', query)
        if id_match:
            return id_match.group(0)
        
        # Try to extract from context
        if context and "collection_id" in context:
            return context["collection_id"]
        
        # Check for collection name references
        query_lower = query.lower()
        if "auth" in query_lower:
            return "coll_123456"
        elif "user" in query_lower:
            return "coll_123457"
        elif "payment" in query_lower:
            return "coll_123458"
        
        # Default
        return "coll_123456"
    
    def _calculate_duration(self, started_at: Optional[str], finished_at: Optional[str]) -> str:
        """Calculate duration between two timestamps."""
        if not started_at or not finished_at:
            return "Unknown"
        
        try:
            from datetime import datetime
            start = datetime.fromisoformat(started_at.replace('Z', '+00:00'))
            end = datetime.fromisoformat(finished_at.replace('Z', '+00:00'))
            duration = (end - start).total_seconds()
            return f"{duration:.2f}s"
        except:
            return "Unknown"
    
    def _calculate_success_rate(self, requests_stats: Dict[str, int]) -> str:
        """Calculate success rate percentage."""
        total = requests_stats.get("total", 0)
        failed = requests_stats.get("failed", 0)
        
        if total == 0:
            return "0%"
        
        success_rate = ((total - failed) / total) * 100
        return f"{success_rate:.1f}%"
    
    def _get_verdict(self, requests_stats: Dict[str, int], assertions_stats: Dict[str, int]) -> str:
        """Get overall test verdict."""
        req_failed = requests_stats.get("failed", 0)
        assert_failed = assertions_stats.get("failed", 0)
        
        if req_failed == 0 and assert_failed == 0:
            return "✅ All tests passed"
        elif req_failed <= 2 and assert_failed <= 5:
            return "⚠️ Some tests failed"
        else:
            return "❌ Multiple failures detected"


# Singleton instance
postman_server = PostmanServer()
