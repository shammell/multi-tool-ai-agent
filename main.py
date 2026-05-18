import asyncio
import sys
import os
import io
from src.agent import MultiToolAgent
from src.schemas.agent_schemas import AgentRequest

try:
    from config.settings import settings
    MAX_MEMORY_MB = settings.MAX_MEMORY_MB
except ImportError:
    MAX_MEMORY_MB = 250

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")


async def demo_workflow():
    print("\n" + "=" * 70)
    print("Multi-Tool Agent - Interactive Demo")
    print("=" * 70)

    agent = MultiToolAgent(max_memory_mb=MAX_MEMORY_MB)

    print("\n[1] PARALLEL WORKFLOW: Search + Database Insert")
    print("-" * 70)

    request_parallel = AgentRequest(
        workflow_type="parallel",
        tools=["web_search", "database"],
        tool_inputs=[
            {"query": "asyncio Python concurrency", "max_results": 3},
            {
                "operation": "insert",
                "table": "search_results",
                "data": {
                    "query": "asyncio",
                    "title": "Demo Result",
                    "link": "http://demo.com",
                    "body": "Demonstration search result",
                },
            },
        ],
    )

    response_parallel = await agent.run_workflow(request_parallel)
    print(f"Status: {response_parallel.status}")
    print(f"Execution time: {response_parallel.total_execution_time_ms:.2f}ms")
    print(f"Memory used: {response_parallel.memory_used_mb:.2f}MB")
    print(f"Tools executed: {len(response_parallel.results)}")

    for result in response_parallel.results:
        print(f"\n  Tool: {result.tool_name}")
        print(f"  Status: {result.status}")
        print(f"  Time: {result.execution_time_ms:.2f}ms")
        if result.status == "error":
            print(f"  Error: {result.error_message}")

    print("\n[2] SEQUENTIAL WORKFLOW: Search → Database Insert")
    print("-" * 70)

    request_sequential = AgentRequest(
        workflow_type="sequential",
        tools=["web_search", "database"],
        tool_inputs=[
            {"query": "machine learning Python", "max_results": 2},
            {
                "operation": "insert",
                "table": "logs",
                "data": {
                    "level": "INFO",
                    "message": "Sequential workflow completed",
                    "context": '{"workflow": "demo"}',
                },
            },
        ],
    )

    response_sequential = await agent.run_workflow(request_sequential)
    print(f"Status: {response_sequential.status}")
    print(f"Execution time: {response_sequential.total_execution_time_ms:.2f}ms")
    print(f"Memory used: {response_sequential.memory_used_mb:.2f}MB")

    print("\n[3] DATABASE QUERY: Retrieve Logged Records")
    print("-" * 70)

    request_query = AgentRequest(
        workflow_type="sequential",
        tools=["database"],
        tool_inputs=[
            {
                "operation": "select",
                "table": "logs",
            },
        ],
    )

    response_query = await agent.run_workflow(request_query)
    print(f"Status: {response_query.status}")

    for result in response_query.results:
        if result.status == "success" and result.result:
            rows = result.result.get("rows_returned", [])
            print(f"Records found: {len(rows)}")
            for row in rows[:2]:
                print(f"  {row}")

    print("\n" + "=" * 70)
    print("Demo Complete")
    print("=" * 70 + "\n")

    await agent.cleanup()


if __name__ == "__main__":
    try:
        asyncio.run(demo_workflow())
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
