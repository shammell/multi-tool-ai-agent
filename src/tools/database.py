import aiosqlite
import json
from datetime import datetime
from .base import BaseTool
from ..schemas.tool_schemas import DatabaseInput, DatabaseOutput


class DatabaseTool(BaseTool):
    def __init__(self, db_path: str = "data/agent.db"):
        super().__init__("database")
        self.db_path = db_path
        self._conn = None

    async def execute(self, input_data: DatabaseInput) -> DatabaseOutput:
        try:
            await self._ensure_connection()
            await self._ensure_tables()

            if input_data.operation == "insert":
                rows_affected = await self._insert(input_data.table, input_data.data)
                return DatabaseOutput(
                    operation="insert",
                    table=input_data.table,
                    rows_affected=rows_affected,
                )
            elif input_data.operation == "select":
                rows = await self._select(input_data.table, input_data.where_clause)
                return DatabaseOutput(
                    operation="select",
                    table=input_data.table,
                    rows_affected=0,
                    rows_returned=rows,
                )
            elif input_data.operation == "update":
                rows_affected = await self._update(
                    input_data.table, input_data.data, input_data.where_clause
                )
                return DatabaseOutput(
                    operation="update",
                    table=input_data.table,
                    rows_affected=rows_affected,
                )
            elif input_data.operation == "delete":
                rows_affected = await self._delete(input_data.table, input_data.where_clause)
                return DatabaseOutput(
                    operation="delete",
                    table=input_data.table,
                    rows_affected=rows_affected,
                )
        except Exception as e:
            raise ValueError(f"Database operation failed: {str(e)}")

    async def _ensure_connection(self):
        if self._conn is None:
            self._conn = await aiosqlite.connect(self.db_path)

    async def _ensure_tables(self):
        if self._conn is None:
            return

        schema = {
            "search_results": """
                CREATE TABLE IF NOT EXISTS search_results (
                    id INTEGER PRIMARY KEY,
                    query TEXT NOT NULL,
                    title TEXT,
                    link TEXT,
                    body TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
            "sessions": """
                CREATE TABLE IF NOT EXISTS sessions (
                    id INTEGER PRIMARY KEY,
                    session_id TEXT UNIQUE NOT NULL,
                    data JSON,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
            "logs": """
                CREATE TABLE IF NOT EXISTS logs (
                    id INTEGER PRIMARY KEY,
                    level TEXT,
                    message TEXT,
                    context JSON,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
        }

        for table, create_sql in schema.items():
            await self._conn.execute(create_sql)
        await self._conn.commit()

    async def _insert(self, table: str, data: dict) -> int:
        if not data:
            return 0

        cols = ", ".join(data.keys())
        placeholders = ", ".join(["?" for _ in data.keys()])
        sql = f"INSERT INTO {table} ({cols}) VALUES ({placeholders})"

        cursor = await self._conn.execute(sql, tuple(data.values()))
        await self._conn.commit()
        return cursor.rowcount

    async def _select(self, table: str, where_clause: str = None) -> list:
        sql = f"SELECT * FROM {table}"
        if where_clause:
            sql += f" WHERE {where_clause}"

        cursor = await self._conn.execute(sql)
        rows = await cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        return [dict(zip(columns, row)) for row in rows]

    async def _update(self, table: str, data: dict, where_clause: str = None) -> int:
        if not data:
            return 0

        set_clause = ", ".join([f"{k} = ?" for k in data.keys()])
        sql = f"UPDATE {table} SET {set_clause}"
        if where_clause:
            sql += f" WHERE {where_clause}"

        cursor = await self._conn.execute(sql, tuple(data.values()))
        await self._conn.commit()
        return cursor.rowcount

    async def _delete(self, table: str, where_clause: str = None) -> int:
        sql = f"DELETE FROM {table}"
        if where_clause:
            sql += f" WHERE {where_clause}"

        cursor = await self._conn.execute(sql)
        await self._conn.commit()
        return cursor.rowcount

    async def validate_input(self, input_data: dict) -> DatabaseInput:
        return DatabaseInput(**input_data)

    async def close(self):
        if self._conn:
            await self._conn.close()
            self._conn = None
