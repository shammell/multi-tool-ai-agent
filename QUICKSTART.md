# Quick Start Guide

## 1️⃣ Setup (5 minutes)

```bash
# Clone or navigate to project
cd C:\Users\AK\03-Multi-Tool-Agent

# Install dependencies
pip install -r requirements.txt

# Optional: Configure email notifications
cp config/.env.example .env
# Edit .env with SMTP credentials if you want email notifications
```

## 2️⃣ Run Web Dashboard

```bash
streamlit run app.py
```

Browser opens at: http://localhost:8501

## 3️⃣ First Workflow

1. **Select Workflow**: "Parallel" (faster)
2. **Enter Query**: "Python async programming"
3. **Set Results**: 5 (default)
4. **Check Settings**: 
   - ✅ Include Web Search
   - ✅ Save Results to Database
   - ☐ Send Email (optional)
5. **Click**: "▶️ Execute Workflow"

## 4️⃣ View Results

Dashboard shows:
- ✅ **Status**: Success/Failed
- ⏱️ **Time**: Execution time in ms
- 💾 **Memory**: RAM used
- 📊 **Tools**: Performance table
- 🔍 **Results**: Expandable search cards
- 🗄️ **Database**: Historical records

## 5️⃣ Try Sequential Mode

1. Select "Sequential" 
2. Same query
3. Watch tools execute one-by-one
4. Compare time vs Parallel

## Features at a Glance

| Feature | Type | Status |
|---------|------|--------|
| Web Search | DuckDuckGo | ✅ Active |
| Database Storage | SQLite | ✅ Auto-save |
| Email Notifications | SMTP | ⚙️ Optional |
| Parallel Execution | asyncio | ✅ Fast |
| Memory Monitoring | Real-time | ✅ <60MB |

## Common Queries to Try

```
Python asyncio concurrency
Machine learning frameworks 2024
FastAPI best practices
Docker containerization guide
Kubernetes deployment
Database optimization
API design patterns
Cloud computing trends
```

## Troubleshooting

**Search returns no results?**
- Try simpler query terms
- Check internet connection

**Database empty?**
- Ensure "Save Results to Database" is checked
- Run at least one search first

**Want email notifications?**
- Edit `.env` with Gmail/SMTP credentials
- Use Gmail App Password (not regular password)
- Check "Send Email Notification" in app

**App running slow?**
- Close other applications
- Sequential mode is slower (by design)
- Try Parallel mode

## File Structure

```
📦 03-Multi-Tool-Agent
├── 📄 app.py              ← Run this for web dashboard
├── 📄 main.py             ← CLI demo
├── 📁 src/
│   ├── agent.py           ← Core orchestrator
│   ├── orchestrator.py    ← Execution engine
│   ├── tools/             ← Web search, DB, Email
│   └── schemas/           ← Pydantic models
├── 📁 tests/              ← Unit tests
├── 📁 data/               ← SQLite database
├── 📁 config/             ← Settings & .env
└── 📄 requirements.txt    ← Dependencies
```

## Next Steps

1. ✅ Run dashboard (`streamlit run app.py`)
2. ✅ Try a few searches
3. ✅ Check database records
4. ✅ Compare Parallel vs Sequential
5. ✅ Configure email (optional)
6. ✅ Run tests: `pytest tests/ -v`
7. ✅ Read [APP_DOCS.md](APP_DOCS.md) for advanced usage
8. ✅ Explore [README.md](README.md) for architecture

## Need Help?

- **Docs**: See [README.md](README.md) and [APP_DOCS.md](APP_DOCS.md)
- **Tests**: `pytest tests/ -v`
- **Source**: Check `src/agent.py` and `src/orchestrator.py`
- **CLI**: `python main.py` for command-line demo

## Performance Tips

- 🚀 **Use Parallel mode** for 50% speed improvement
- 📊 **Limit results** to 5-10 for faster responses
- 🗄️ **Check database** instead of searching again
- 💾 **Clear cache** periodically (Sidebar → Clear Session)

---

**Happy orchestrating!** 🤖
