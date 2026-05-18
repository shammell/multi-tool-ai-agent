from typing import Dict, Any, Optional
from .schemas.agent_schemas import AgentRequest, AgentResponse
from .orchestrator import Orchestrator
from .tools import TOOL_REGISTRY
from .utils import get_logger

logger = get_logger(__name__)

try:
    from config.settings import settings
    DEFAULT_MAX_MEMORY = settings.MAX_MEMORY_MB
except ImportError:
    DEFAULT_MAX_MEMORY = 250


class MultiToolAgent:
    def __init__(self, max_memory_mb: int = None):
        if max_memory_mb is None:
            max_memory_mb = DEFAULT_MAX_MEMORY
        self.orchestrator = Orchestrator(max_memory_mb)
        self.tools = {}
        self._initialize_tools()

    def _initialize_tools(self):
        for tool_name, tool_class in TOOL_REGISTRY.items():
            if tool_name == "web_search":
                self.tools[tool_name] = tool_class()
            elif tool_name == "database":
                self.tools[tool_name] = tool_class()
            elif tool_name == "email":
                self.tools[tool_name] = None

    def register_email_tool(self, smtp_host: str, smtp_port: int, username: str, password: str, use_tls: bool = True):
        from .tools import EmailTool
        self.tools["email"] = EmailTool(smtp_host, smtp_port, username, password, use_tls)
        logger.info("Email tool registered")

    async def run_workflow(self, request: AgentRequest) -> AgentResponse:
        logger.info(f"Starting {request.workflow_type} workflow with tools: {request.tools}")

        if not self._validate_tools(request.tools):
            return AgentResponse(
                status="error",
                workflow_type=request.workflow_type,
                results=[],
                total_execution_time_ms=0,
                memory_used_mb=0,
            )

        response = await self.orchestrator.execute(request, self.tools)
        logger.info(f"Workflow completed with status: {response.status}")
        return response

    def _validate_tools(self, tool_names: list) -> bool:
        for tool_name in tool_names:
            if tool_name not in self.tools or self.tools[tool_name] is None:
                logger.error(f"Tool '{tool_name}' not available")
                return False
        return True

    async def cleanup(self):
        if "database" in self.tools:
            await self.tools["database"].close()
        logger.info("Agent cleanup complete")
