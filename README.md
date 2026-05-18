# Multi-Tool Agent

Production-grade AI orchestration system with web search, database persistence, and email dispatch. Supports parallel/sequential tool execution with <60MB RAM footprint.

## Features

- **Web Search Tool**: DuckDuckGo async integration with HTML sanitization
- **Database Tool**: Async SQLite wrapper for persistence (search results, logs, sessions)
- **Email Tool**: SMTP with TLS + MIME multipart messages
- **Parallel/Sequential Execution**: `asyncio.gather()` for parallel, pipeline for sequential
- **Strict Schemas**: Pydantic v2 validation on all I/O
- **Memory Monitoring**: Real-time RAM tracking, enforces <60MB constraint
- **Error Resilience**: Circuit breaker pattern, graceful degradation

## Architecture

```
src/
├── agent.py              # Main agent coordinator
├── orchestrator.py       # Execution engine (parallel/sequential)
├── schemas/
│   ├── tool_schemas.py   # Tool I/O models
│   ├── agent_schemas.py  # Workflow models
│   └── config_schemas.py # Configuration
├── tools/
│   ├── base.py           # Abstract BaseTool
│   ├── web_search.py     # DuckDuckGo search
│   ├── database.py       # Async SQLite
│   └── email_tool.py     # SMTP dispatcher
└── utils/
    ├── memory_monitor.py # RAM tracking
    └── logger.py         # Logging
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp config/.env.example .env
# Edit .env with your SMTP credentials (optional for demo)
```

### 3. Run CLI Demo

```bash
python main.py
```

### 4. Run Web Dashboard (Streamlit)

```bash
streamlit run app.py
```

Opens browser at: `http://localhost:8501`

For detailed dashboard docs, see [APP_DOCS.md](APP_DOCS.md)

## Workflows

### Parallel Execution

Execute multiple tools simultaneously:

```python
request = AgentRequest(
    workflow_type="parallel",
    tools=["web_search", "database"],
    tool_inputs=[
        {"query": "Python asyncio", "max_results": 5},
        {"operation": "insert", "table": "logs", "data": {...}}
    ]
)

response = await agent.run_workflow(request)
```

### Sequential Execution

Execute tools in order with result chaining:

```python
request = AgentRequest(
    workflow_type="sequential",
    tools=["web_search", "database"],
    tool_inputs=[
        {"query": "machine learning", "max_results": 3},
        {"operation": "insert", "table": "search_results", "data": {...}}
    ]
)

response = await agent.run_workflow(request)
```

## Tools

### Web Search

```python
SearchInput(query="asyncio Python", max_results=5)
# Returns: SearchOutput with sanitized results
```

### Database

```python
# Insert
DatabaseInput(operation="insert", table="logs", data={"level": "INFO", "message": "..."})

# Select
DatabaseInput(operation="select", table="logs")

# Update/Delete support
```

### Email (Optional)

```python
# Register SMTP credentials
agent.register_email_tool(
    smtp_host="smtp.gmail.com",
    smtp_port=587,
    username="your@gmail.com",
    password="app_password",
    use_tls=True
)

# Send email
EmailInput(recipient="user@example.com", subject="...", body="...")
```

## Testing

```bash
# Run all tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=src --cov-report=term-missing

# Specific test file
pytest tests/test_tools.py -v
```

## Performance

- **Web search latency**: <1s (DuckDuckGo)
- **Database operations**: <10ms (SQLite)
- **Parallel overhead**: ~10ms (asyncio coordination)
- **Total RAM**: <60MB (enforced)
- **Memory per search**: <5MB (text truncation)

## Configuration

Edit `.env`:

```
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
DATABASE_PATH=data/agent.db
LOG_LEVEL=INFO
MAX_MEMORY_MB=60
```

## Schemas

### AgentRequest

```python
{
    "workflow_type": "parallel|sequential",
    "tools": ["web_search", "database", "email"],
    "tool_inputs": [{...}, {...}],
    "timeout_seconds": 30
}
```

### AgentResponse

```python
{
    "status": "success|partial|error",
    "workflow_type": "parallel",
    "results": [
        {
            "tool_name": "web_search",
            "status": "success",
            "result": {...},
            "execution_time_ms": 450
        }
    ],
    "total_execution_time_ms": 500,
    "memory_used_mb": 2.5
}
```

## Security

- No `eval()` or `exec()`
- Parameterized SQL queries (prevent injection)
- SMTP TLS encryption
- Input validation (Pydantic)
- HTML sanitization (search results)

## Dependencies

- `pydantic==2.8.2` - Validation
- `duckduckgo-search==6.1.7` - Web search
- `aiosqlite==0.20.0` - Async DB
- `aiohttp==3.9.5` - HTTP client
- `python-dotenv==1.0.1` - Config
- Standard lib: `smtplib`, `sqlite3`, `asyncio`

## License

MIT
