import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from src.tools.web_search import WebSearchTool
from src.tools.database import DatabaseTool
from src.schemas.tool_schemas import SearchInput, DatabaseInput


@pytest.mark.asyncio
async def test_web_search_tool_execute():
    tool = WebSearchTool()
    input_data = SearchInput(query="Python async", max_results=3)

    with patch.object(tool, '_search_sync') as mock_search:
        from src.schemas.tool_schemas import SearchResult
        mock_search.return_value = [
            SearchResult(title="Test 1", link="http://test1.com", body="Body 1"),
            SearchResult(title="Test 2", link="http://test2.com", body="Body 2"),
        ]

        result = await tool.execute(input_data)

        assert result.query == "Python async"
        assert len(result.results) == 2
        assert result.total_results == 2
        assert "Test 1" in result.sanitized_text


@pytest.mark.asyncio
async def test_web_search_validate_input():
    tool = WebSearchTool()
    input_dict = {"query": "test", "max_results": 5}

    validated = await tool.validate_input(input_dict)
    assert validated.query == "test"
    assert validated.max_results == 5


@pytest.mark.asyncio
async def test_database_tool_insert():
    tool = DatabaseTool(":memory:")
    await tool._ensure_connection()
    await tool._ensure_tables()

    input_data = DatabaseInput(
        operation="insert",
        table="logs",
        data={"level": "INFO", "message": "Test log"},
    )

    result = await tool.execute(input_data)

    assert result.operation == "insert"
    assert result.rows_affected > 0


@pytest.mark.asyncio
async def test_database_tool_select():
    tool = DatabaseTool(":memory:")
    await tool._ensure_connection()
    await tool._ensure_tables()

    insert_input = DatabaseInput(
        operation="insert",
        table="logs",
        data={"level": "WARNING", "message": "Test"},
    )
    await tool.execute(insert_input)

    select_input = DatabaseInput(
        operation="select",
        table="logs",
    )
    result = await tool.execute(select_input)

    assert result.operation == "select"
    assert result.rows_returned is not None
    assert len(result.rows_returned) > 0


def test_search_input_validation():
    with pytest.raises(Exception):
        SearchInput(query="", max_results=5)

    with pytest.raises(Exception):
        SearchInput(query="test", max_results=100)


def test_database_input_validation():
    with pytest.raises(Exception):
        DatabaseInput(operation="invalid", table="test")

    valid = DatabaseInput(operation="select", table="test")
    assert valid.operation == "select"
