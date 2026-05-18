# Running the Web Dashboard

## If You Get: "streamlit is not recognized"

### Fix 1: Install Streamlit

```bash
python -m pip install --user streamlit pandas
```

Wait for: `Successfully installed streamlit`

### Fix 2: Run with Python Module

Use this command (works on all systems):

```bash
python -m streamlit run app.py
```

**NOT**:
```bash
streamlit run app.py  # ❌ May fail
```

---

## Running the App

### Step 1: Open Terminal

```bash
cd C:\Users\AK\03-Multi-Tool-Agent
```

### Step 2: Install Dependencies (First Time Only)

```bash
python -m pip install -r requirements.txt
```

Or just install streamlit if you have the rest:

```bash
python -m pip install --user streamlit pandas
```

### Step 3: Run the App

```bash
python -m streamlit run app.py
```

### Step 4: Wait for Message

```
  You can now view your Streamlit app in your browser.

  URL: http://localhost:8501
```

### Step 5: Open Browser

Click the link or go to: http://localhost:8501

---

## You Should See

```
🤖 Multi-Tool Agent Dashboard
(with form for workflow configuration)
```

If you see this → **Success!** ✅

---

## First Test

1. **Search Query**: "Python asyncio"
2. **Workflow Type**: Parallel
3. **Click**: "▶️ Execute Workflow"
4. **Wait**: 2-5 seconds
5. **See**: Results in cards + database records

---

## Troubleshooting

### "No module named streamlit"

```bash
python -m pip install --user streamlit
```

### Port 8501 already in use

```bash
python -m streamlit run app.py --server.port 8502
```

(Use 8502 instead of 8501)

### App freezes

Press `Ctrl+C` and restart:

```bash
python -m streamlit run app.py
```

### Errors about psutil

```bash
python -m pip install --user psutil
```

---

## Stop the App

Press `Ctrl+C` in terminal

---

## Correct Command

**Always use**:
```bash
python -m streamlit run app.py
```

This works on Windows, Mac, Linux. ✅
