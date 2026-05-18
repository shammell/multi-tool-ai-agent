import pytest
from src.agent import MultiToolAgent
from src.schemas.agent_schemas import AgentRequest


@pytest.mark.asyncio
async def test_agent_initialization():
    agent = MultiToolAgent(max_memory_mb=60)

    assert "web_search" in agent.tools
    assert "database" in agent.tools
    assert agent.tools["web_search"] is not None
    assert agent.tools["database"] is not None


@pytest.mark.asyncio
async def test_agent_validate_tools():
    agent = MultiToolAgent()

    valid = agent._validate_tools(["web_search", "database"])
    assert valid is True

    invalid = agent._validate_tools(["web_search", "nonexistent"])
    assert invalid is False


@pytest.mark.asyncio
async def test_agent_run_workflow_invalid_tool():
    agent = MultiToolAgent()

    request = AgentRequest(
        workflow_type="parallel",
        tools=["nonexistent"],
        tool_inputs=[{}],
    )

    response = await agent.run_workflow(request)
    assert response.status == "error"


@pytest.mark.asyncio
async def test_agent_cleanup():
    agent = MultiToolAgent()
    await agent.cleanup()
