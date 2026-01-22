"""Base MCP Server implementation."""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from datetime import datetime
from utils.logger import get_logger

logger = get_logger(__name__)


class BaseServer(ABC):
    """
    Base class for all MCP servers.
    
    Provides common functionality and interface for MCP protocol compliance.
    """
    
    def __init__(self, name: str, version: str = "1.0.0"):
        """
        Initialize the MCP server.
        
        Args:
            name: Server name
            version: Server version
        """
        self.name = name
        self.version = version
        self.created_at = datetime.now()
        self.request_count = 0
        
        logger.info(f"Initialized {self.name} server v{self.version}")
    
    @abstractmethod
    async def handle_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Handle a natural language query.
        
        Args:
            query: Natural language query string
            context: Optional context information
            
        Returns:
            Query result
        """
        pass
    
    @abstractmethod
    def get_capabilities(self) -> List[str]:
        """
        Get list of server capabilities.
        
        Returns:
            List of capability names
        """
        pass
    
    def get_metadata(self) -> Dict[str, Any]:
        """
        Get server metadata.
        
        Returns:
            Metadata dictionary
        """
        return {
            "name": self.name,
            "version": self.version,
            "created_at": self.created_at.isoformat(),
            "request_count": self.request_count,
            "capabilities": self.get_capabilities(),
            "status": "active"
        }
    
    def increment_request_count(self):
        """Increment the request counter."""
        self.request_count += 1
        
    async def health_check(self) -> Dict[str, Any]:
        """
        Perform health check.
        
        Returns:
            Health status
        """
        return {
            "status": "healthy",
            "server": self.name,
            "uptime_seconds": (datetime.now() - self.created_at).total_seconds(),
            "request_count": self.request_count
        }
    
    def _format_error(self, error: Exception) -> Dict[str, Any]:
        """
        Format error response.
        
        Args:
            error: Exception that occurred
            
        Returns:
            Formatted error dictionary
        """
        logger.error(f"Error in {self.name}: {str(error)}")
        return {
            "error": True,
            "message": str(error),
            "type": type(error).__name__,
            "server": self.name
        }
    
    def _format_success(self, data: Any, message: str = "Success") -> Dict[str, Any]:
        """
        Format success response.
        
        Args:
            data: Response data
            message: Success message
            
        Returns:
            Formatted response dictionary
        """
        return {
            "success": True,
            "message": message,
            "data": data,
            "server": self.name,
            "timestamp": datetime.now().isoformat()
        }
