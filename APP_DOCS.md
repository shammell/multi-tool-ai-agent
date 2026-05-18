# Multi-Tool Agent Web Dashboard

Beautiful Streamlit-based frontend for the Multi-Tool Agent orchestration system.

## Features

### 🎯 Workflow Selection
- **Parallel Mode**: Execute web search and database operations simultaneously
- **Sequential Mode**: Execute tools in order with state chaining

### 🔍 Search Configuration
- Natural language search queries
- Adjustable result limit (1-10 results)
- HTML sanitization built-in
- Real-time result display

### 📧 Email Integration (Optional)
- Send notification emails to recipients
- MIME multipart message support
- TLS-encrypted SMTP connections
- Requires `.env` configuration

### 🗄️ Database Persistence
- Automatic result storage
- SQLite backend with async support
- Real-time record retrieval
- Browse all execution history

### 📊 Real-Time Monitoring
- Execution time metrics
- Memory usage tracking (<60MB constraint)
- Individual tool performance stats
- Status indicators per tool

## Running the App

### Start Streamlit Server

```bash
streamlit run app.py
```

Opens browser at: `http://localhost:8501`

### Configure Email (Optional)

Create `.env` file:

```
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
```

For Gmail:
1. Enable 2FA
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Use App Password in `SMTP_PASSWORD`

## Usage

### Basic Search Workflow

1. **Select Workflow Type**: "Parallel" or "Sequential"
2. **Enter Search Query**: "Python asyncio", "machine learning", etc.
3. **Adjust Settings**: 
   - Search Results: 1-10
   - Timeout: 5-120 seconds
4. **Choose Tools**:
   - ✅ Include Web Search
   - ✅ Save Results to Database
   - ☐ Send Email Notification
5. **Click "Execute Workflow"**

### Monitor Execution

Dashboard displays:
- Status: ✅ Success or ⚠️ Partial
- Execution Time: Milliseconds per tool
- Memory Usage: Delta in MB
- Tool Details: Table with performance metrics

### View Results

- **Search Results**: Expandable cards with title, URL, summary
- **Database Records**: Dataframe with all historical searches
- **Execution Logs**: Tool-by-tool breakdown

## Architecture

```
app.py
├── Streamlit UI components
├── Form handling (workflow type, query, email)
├── Agent orchestration (asyncio)
├── Results visualization (metrics, dataframes)
└── Session caching (@st.cache_resource)
```

### Integration Points

```python
from src.agent import MultiToolAgent
from src.schemas.agent_schemas import AgentRequest

agent = MultiToolAgent(max_memory_mb=60)
response = await agent.run_workflow(request)
```

## Performance

- **Page Load**: <500ms (cached agent)
- **Web Search**: 1-5s (DuckDuckGo API)
- **Database Insert**: <100ms
- **Parallel Execution**: ~50% faster than sequential
- **Memory Footprint**: 4-8MB per request

## Configuration

### Sidebar Options

- **Workflow Type Selector**: Dropdown (Parallel/Sequential)
- **Search Results Slider**: 1-10 results
- **Timeout Setting**: 5-120 seconds
- **Database Toggle**: Save results
- **Email Toggle**: Send notifications

### Advanced Settings

- Show in sidebar with checkbox
- Database path: `data/agent.db`
- Max memory: `60 MB`
- Cache: Enabled for agent instance

## Troubleshooting

### Email Not Sending
- Check `.env` file has SMTP credentials
- Verify email syntax (valid@example.com)
- For Gmail: Use App Password, not regular password
- Check SMTP host/port settings

### Search Returns No Results
- Try broader query terms
- Increase result limit
- Check DuckDuckGo API status
- Verify internet connection

### Database Showing Empty
- Ensure "Save Results to Database" is checked
- Run at least one workflow
- Check `data/agent.db` file exists

### Memory Usage High
- Close other applications
- Reduce search result limit
- Restart Streamlit app

## API Response Format

### AgentResponse

```json
{
  "status": "success",
  "workflow_type": "parallel",
  "results": [
    {
      "tool_name": "web_search",
      "status": "success",
      "result": {
        "query": "Python asyncio",
        "results": [
          {
            "title": "...",
            "link": "...",
            "body": "..."
          }
        ],
        "total_results": 5,
        "sanitized_text": "..."
      },
      "execution_time_ms": 4500
    }
  ],
  "total_execution_time_ms": 4500,
  "memory_used_mb": 2.3
}
```

## UI Components

### Header
- Title: "🤖 Multi-Tool Agent Dashboard"
- Tagline: Workflow orchestration description

### Controls Row
- Workflow Type (Dropdown)
- Search Results (Slider)
- Memory Usage (Metric)

### Configuration Section
- Search Query (Text Input)
- Include Web Search (Checkbox)
- Email Recipient (Text Input)
- Send Email Notification (Checkbox)

### Execution Section
- Timeout Setting (Slider)
- Save to Database (Checkbox)
- Execute Workflow (Primary Button)

### Results Section
- Status Metrics: Status, Execution Time, Memory Delta
- Tool Details: Dataframe with performance breakdown
- Search Results: Expandable cards
- Database Records: Dataframe with history

### Sidebar
- About section (features, capabilities)
- Advanced Settings (toggle)
- Session Controls (Clear Cache)
- Help links

## CSS/Styling

- **Theme**: Streamlit default (light/dark auto)
- **Layout**: Wide (use_container_width=True)
- **Colors**: Status indicators (✅ green, ❌ red, ⚠️ yellow)
- **Fonts**: Monospace for code/data

## Future Enhancements

- [ ] Custom tool registration UI
- [ ] Workflow template library
- [ ] Export results to CSV/JSON
- [ ] Execution history graphs
- [ ] Email template customization
- [ ] API endpoint for webhooks
- [ ] Multi-user dashboard
- [ ] Rate limiting controls
