from langchain.tools import BaseTool
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class SentimentTool(BaseTool):
    """Base class for all sentiment analysis tools"""
    name: str = "sentiment_tool"
    description: str = "Base sentiment analysis tool"
    
    def __init__(self):
        super().__init__()
        self.setup_clients()
    
    def setup_clients(self):
        """Initialize API clients, databases, etc."""
        pass
    
    def _run(self, **kwargs) -> Dict[str, Any]:
        """Execute tool and return structured results"""
        try:
            return self.execute(**kwargs)
        except Exception as e:
            logger.error(f"Tool {self.name} failed: {str(e)}")
            return self.handle_error(e)
    
    def execute(self, **kwargs) -> Dict[str, Any]:
        """Tool-specific implementation - override in subclasses"""
        raise NotImplementedError
    
    def handle_error(self, error: Exception) -> Dict[str, Any]:
        """Standardized error handling"""
        return {
            "success": False,
            "error": str(error),
            "error_type": type(error).__name__,
            "suggestion": "Tool failed - agent should adapt strategy"
        }