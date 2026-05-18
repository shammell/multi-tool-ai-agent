import pytest
from unittest.mock import AsyncMock, MagicMock
from src.orchestrator import Orchestrator
from src.schemas.agent_schemas import AgentRequest, ToolResult


@pytest.mark.asyncio
async def test_orchestrator_parallel_execution():
    orchestrator = Orchestrator()

    tool1 = AsyncMock()
    tool1.validate_input = AsyncMock(return_value={"result": "tool1"})
    tool1.execute = AsyncMock(return_value=MagicMock(dict=lambda: {"result": "tool1"}))

    tool2 = AsyncMock()
    tool2.validate_input = AsyncMock(return_value={"result": "tool2"})
    tool2.execute = AsyncMock(return_value=MagicMock(dict=lambda: {"result": "tool2"}))

    request = AgentRequest(
        workflow_type="parallel",
        tools=["tool1", "tool2"],
        tool_inputs=[{}, {}],
    )

    tools = {"tool1": tool1, "tool2": tool2}
    response = await orchestrator.execute(request, tools)

    assert response.status in ["success", "partial"]
    assert len(response.results) == 2


@pytest.mark.asyncio
async def test_orchestrator_sequential_execution():
    orchestrator = Orchestrator()

    tool1 = AsyncMock()
    tool1.validate_input = AsyncMock(return_value={})
    tool1.execute = AsyncMock(return_value=MagicMock(dict=lambda: {"result": "tool1"}))

    request = AgentRequest(
        workflow_type="sequential",
        tools=["tool1"],
        tool_inputs=[{}],
    )

    tools = {"tool1": tool1}
    response = await orchestrator.execute(request, tools)

    assert response.status in ["success", "partial"]
    assert response.workflow_type == "sequential"


@pytest.mark.asyncio
async def test_orchestrator_memory_constraint():
    orchestrator = Orchestrator(max_memory_mb=1)

    tool1 = AsyncMock()
    request = AgentRequest(
        workflow_type="parallel",
        tools=["tool1"],
        tool_inputs=[{}],
    )

    tools = {"tool1": tool1}

    with pytest.raises(MemoryError):
        await orchestrator.execute(request, tools)
