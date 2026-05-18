import asyncio
import time
from typing import List, Dict, Any
from pydantic import BaseModel
from .schemas.agent_schemas import AgentRequest, AgentResponse, ToolResult
from .utils import get_memory_usage, check_memory_constraint, get_logger

logger = get_logger(__name__)


class Orchestrator:
    def __init__(self, max_memory_mb: int = 60):
        self.max_memory_mb = max_memory_mb

    async def execute(self, request: AgentRequest, tools: Dict[str, Any]) -> AgentResponse:
        start_time = time.time()
        initial_memory = get_memory_usage()

        check_memory_constraint(self.max_memory_mb)

        try:
            if request.workflow_type == "parallel":
                results = await self._execute_parallel(request, tools)
            else:
                results = await self._execute_sequential(request, tools)

            status = "success" if all(r.status == "success" for r in results) else "partial"
        except Exception as e:
            logger.error(f"Orchestration error: {str(e)}")
            status = "error"
            results = []

        final_memory = get_memory_usage()
        execution_time = (time.time() - start_time) * 1000

        return AgentResponse(
            status=status,
            workflow_type=request.workflow_type,
            results=results,
            total_execution_time_ms=execution_time,
            memory_used_mb=final_memory - initial_memory,
        )

    async def _execute_parallel(self, request: AgentRequest, tools: Dict[str, Any]) -> List[ToolResult]:
        tasks = []
        for tool_name, tool_input in zip(request.tools, request.tool_inputs):
            if tool_name in tools:
                task = asyncio.create_task(
                    self._execute_tool(tool_name, tool_input, tools[tool_name])
                )
                tasks.append(task)

        results = await asyncio.gather(*tasks, return_exceptions=True)
        return [r if isinstance(r, ToolResult) else ToolResult(
            tool_name="unknown",
            status="error",
            error_message=str(r),
            execution_time_ms=0,
        ) for r in results]

    async def _execute_sequential(self, request: AgentRequest, tools: Dict[str, Any]) -> List[ToolResult]:
        results = []
        for tool_name, tool_input in zip(request.tools, request.tool_inputs):
            if tool_name in tools:
                result = await self._execute_tool(tool_name, tool_input, tools[tool_name])
                results.append(result)

        return results

    async def _execute_tool(self, tool_name: str, tool_input: dict, tool: Any) -> ToolResult:
        start = time.time()
        try:
            check_memory_constraint(self.max_memory_mb)

            input_model = await tool.validate_input(tool_input)
            output = await tool.execute(input_model)

            execution_time = (time.time() - start) * 1000
            logger.info(f"Tool '{tool_name}' executed in {execution_time:.2f}ms")

            return ToolResult(
                tool_name=tool_name,
                status="success",
                result=output.model_dump(),
                execution_time_ms=execution_time,
            )
        except Exception as e:
            execution_time = (time.time() - start) * 1000
            logger.error(f"Tool '{tool_name}' failed: {str(e)}")

            return ToolResult(
                tool_name=tool_name,
                status="error",
                error_message=str(e),
                execution_time_ms=execution_time,
            )
