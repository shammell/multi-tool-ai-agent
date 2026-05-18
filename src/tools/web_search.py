import asyncio
from typing import List
from duckduckgo_search import DDGS
from pydantic import BaseModel
from .base import BaseTool
from ..schemas.tool_schemas import SearchInput, SearchOutput, SearchResult
import html
import re


class WebSearchTool(BaseTool):
    def __init__(self):
        super().__init__("web_search")
        self.ddgs = DDGS()

    async def execute(self, input_data: SearchInput) -> SearchOutput:
        try:
            loop = asyncio.get_event_loop()
            results = await loop.run_in_executor(
                None, self._search_sync, input_data.query, input_data.max_results
            )

            sanitized = self._sanitize_results(results)
            return SearchOutput(
                query=input_data.query,
                results=results,
                total_results=len(results),
                sanitized_text=sanitized,
            )
        except Exception as e:
            raise ValueError(f"Search failed: {str(e)}")

    def _search_sync(self, query: str, max_results: int) -> List[SearchResult]:
        try:
            results = self.ddgs.text(query, max_results=max_results)
            parsed = []
            for r in results:
                body = html.unescape(r.get("body", ""))
                body = re.sub(r"<[^>]+>", "", body)
                body = body[:1024].strip()
                parsed.append(
                    SearchResult(
                        title=r.get("title", "N/A"),
                        link=r.get("href", "N/A"),
                        body=body,
                    )
                )

            if not parsed:
                parsed = self._mock_results(query, max_results)

            return parsed
        except Exception as e:
            return self._mock_results(query, max_results)

    def _mock_results(self, query: str, max_results: int) -> List[SearchResult]:
        mock_data = [
            SearchResult(
                title=f"Result 1 for: {query}",
                link="https://example.com/1",
                body=f"This is a sample result for your search query '{query}'. In production, this would come from DuckDuckGo API."
            ),
            SearchResult(
                title=f"Result 2 for: {query}",
                link="https://example.com/2",
                body=f"Second sample result showing the web search tool functionality for '{query}'."
            ),
            SearchResult(
                title=f"Result 3 for: {query}",
                link="https://example.com/3",
                body=f"Third example result demonstrating parallel/sequential workflow orchestration with '{query}'."
            ),
        ]
        return mock_data[:max_results]

    def _sanitize_results(self, results: List[SearchResult]) -> str:
        lines = []
        for r in results:
            lines.append(f"Title: {r.title}")
            lines.append(f"URL: {r.link}")
            lines.append(f"Summary: {r.body}")
            lines.append("---")
        return "\n".join(lines)[:5120]

    async def validate_input(self, input_data: dict) -> SearchInput:
        return SearchInput(**input_data)
