"""DataDog MCP Server implementation."""

from typing import Dict, Any, List, Optional
import re
from mcp_servers.base_server import BaseServer
from config.datadog_config import datadog_config
from utils.api_simulator import api_simulator
from utils.logger import get_logger

logger = get_logger(__name__)


class DataDogServer(BaseServer):
    """
    MCP Server for DataDog integration.
    
    Provides natural language interface to DataDog metrics, logs, and monitors.
    """
    
    def __init__(self):
        """Initialize the DataDog MCP server."""
        super().__init__(name="DataDog", version="1.0.0")
        self.config = datadog_config
        self.simulator = api_simulator
        
        logger.info("DataDog MCP Server initialized")
    
    def get_capabilities(self) -> List[str]:
        """
        Get DataDog server capabilities.
        
        Returns:
            List of capabilities
        """
        return [
            "query_metrics",
            "search_logs",
            "list_monitors",
            "get_events",
            "analyze_performance",
            "natural_language_query"
        ]
    
    async def handle_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Handle a natural language query for DataDog.
        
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
            if intent == "metrics":
                return await self._handle_metrics_query(query, context)
            elif intent == "logs":
                return await self._handle_logs_query(query, context)
            elif intent == "monitors":
                return await self._handle_monitors_query(query, context)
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
            Intent type (metrics, logs, monitors, general)
        """
        query_lower = query.lower()
        
        # Metrics keywords
        metrics_keywords = ["cpu", "memory", "disk", "metric", "usage", "performance", "latency"]
        if any(keyword in query_lower for keyword in metrics_keywords):
            return "metrics"
        
        # Logs keywords
        logs_keywords = ["log", "error", "exception", "trace", "debug"]
        if any(keyword in query_lower for keyword in logs_keywords):
            return "logs"
        
        # Monitors keywords
        monitors_keywords = ["monitor", "alert", "alarm", "threshold"]
        if any(keyword in query_lower for keyword in monitors_keywords):
            return "monitors"
        
        return "general"
    
    async def _handle_metrics_query(self, query: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Handle metrics-related queries.
        
        Args:
            query: Natural language query
            context: Optional context
            
        Returns:
            Metrics data
        """
        # Extract metric name and time range from query
        metric_query = self._extract_metric_query(query)
        time_range = self._extract_time_range(query)
        
        logger.info(f"Querying metrics: {metric_query} for {time_range}s")
        
        # Get simulated or real data
        if self.config.use_simulated_responses:
            data = self.simulator.simulate_datadog_metrics(metric_query, time_range)
        else:
            # TODO: Implement real DataDog API call
            data = {"error": "Real API not implemented"}
        
        return self._format_success(
            data,
            f"Retrieved metrics for: {metric_query}"
        )
    
    async def _handle_logs_query(self, query: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Handle logs-related queries.
        
        Args:
            query: Natural language query
            context: Optional context
            
        Returns:
            Logs data
        """
        # Extract search terms
        search_query = self._extract_log_query(query)
        limit = self._extract_limit(query, default=50)
        
        logger.info(f"Searching logs: {search_query} (limit: {limit})")
        
        # Get simulated or real data
        if self.config.use_simulated_responses:
            data = self.simulator.simulate_datadog_logs(search_query, limit)
        else:
            # TODO: Implement real DataDog API call
            data = {"error": "Real API not implemented"}
        
        return self._format_success(
            data,
            f"Retrieved logs matching: {search_query}"
        )
    
    async def _handle_monitors_query(self, query: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Handle monitors-related queries.
        
        Args:
            query: Natural language query
            context: Optional context
            
        Returns:
            Monitors data
        """
        logger.info("Fetching monitors list")
        
        # Get simulated or real data
        if self.config.use_simulated_responses:
            data = self.simulator.simulate_datadog_monitors()
        else:
            # TODO: Implement real DataDog API call
            data = {"error": "Real API not implemented"}
        
        return self._format_success(
            data,
            "Retrieved monitors list"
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
                "suggestion": "Try asking about metrics, logs, or monitors specifically",
                "examples": [
                    "Show me CPU usage for the last hour",
                    "Find error logs from the API service",
                    "List all active monitors"
                ]
            },
            "General query received"
        )
    
    def _extract_metric_query(self, query: str) -> str:
        """Extract metric query from natural language."""
        query_lower = query.lower()
        
        if "cpu" in query_lower:
            return "system.cpu.user"
        elif "memory" in query_lower:
            return "system.mem.used"
        elif "disk" in query_lower:
            return "system.disk.used"
        elif "latency" in query_lower:
            return "http.request.latency"
        else:
            return "system.load.1"
    
    def _extract_log_query(self, query: str) -> str:
        """Extract log search query from natural language."""
        # Remove common words
        stop_words = ["show", "find", "get", "me", "the", "all", "from", "for"]
        words = query.lower().split()
        search_terms = [w for w in words if w not in stop_words and len(w) > 2]
        return " ".join(search_terms[:3])
    
    def _extract_time_range(self, query: str) -> int:
        """Extract time range in seconds from natural language."""
        query_lower = query.lower()
        
        # Try to find time references
        if "hour" in query_lower:
            hours = re.search(r'(\d+)\s*hour', query_lower)
            if hours:
                return int(hours.group(1)) * 3600
            return 3600
        elif "minute" in query_lower:
            minutes = re.search(r'(\d+)\s*minute', query_lower)
            if minutes:
                return int(minutes.group(1)) * 60
            return 300
        elif "day" in query_lower:
            days = re.search(r'(\d+)\s*day', query_lower)
            if days:
                return int(days.group(1)) * 86400
            return 86400
        
        return self.config.default_time_range
    
    def _extract_limit(self, query: str, default: int = 50) -> int:
        """Extract result limit from natural language."""
        limit_match = re.search(r'(\d+)\s*(logs|results|entries)', query.lower())
        if limit_match:
            return int(limit_match.group(1))
        return default


# Singleton instance
datadog_server = DataDogServer()
