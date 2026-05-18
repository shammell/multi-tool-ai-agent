from .base import BaseTool
from .web_search import WebSearchTool
from .database import DatabaseTool
from .email_tool import EmailTool

__all__ = ["BaseTool", "WebSearchTool", "DatabaseTool", "EmailTool"]

TOOL_REGISTRY = {
    "web_search": WebSearchTool,
    "database": DatabaseTool,
    "email": EmailTool,
}
