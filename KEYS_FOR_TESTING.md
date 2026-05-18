# Keys & Configuration for Testing

## ✅ No Keys Required (Works Out of Box)

The system works **without any API keys** because:
- ✅ Web search uses **DuckDuckGo** (free, no key needed)
- ✅ Database uses **SQLite** (local file, no key needed)
- ✅ Email is **optional** (skip if no SMTP)

### Test Without Keys

```bash
# 1. Just run it
streamlit run app.py

# 2. In UI:
#    - Enter search query: "Python asyncio"
#    - Select Parallel mode
#    - Click Execute
#    - Results appear in <5 seconds

# NO KEYS NEEDED - It works!
```

---

## 🔧 Optional: Email Configuration

Only needed if you want **email notifications**. Otherwise, skip.

### Option 1: Gmail (Recommended)

**Get Gmail App Password** (2 minutes):

1. Go to: https://myaccount.google.com/apppasswords
2. Sign in (will ask for 2FA code)
3. Select: **Mail** + **Windows Computer**
4. Click **Generate**
5. Copy the 16-character password

**Create `.env` file**:

```bash
cp config/.env.example .env
```

**Edit `.env`**:

```
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_actual_email@gmail.com
SMTP_PASSWORD=xxxx xxxx xxxx xxxx
DATABASE_PATH=data/agent.db
LOG_LEVEL=INFO
MAX_MEMORY_MB=60
```

Replace:
- `your_actual_email@gmail.com` → Your real Gmail
- `xxxx xxxx xxxx xxxx` → The 16-char password from step 5

### Option 2: Other Email (Outlook, Yahoo, etc.)

**Outlook/Hotmail**:
```
SMTP_HOST=smtp-mail.outlook.com
SMTP_PORT=587
SMTP_USER=your_email@outlook.com
SMTP_PASSWORD=your_password
```

**Yahoo**:
```
SMTP_HOST=smtp.mail.yahoo.com
SMTP_PORT=587
SMTP_USER=your_email@yahoo.com
SMTP_PASSWORD=your_app_password
```

**Custom SMTP**:
```
SMTP_HOST=mail.yourdomain.com
SMTP_PORT=587
SMTP_USER=your_username
SMTP_PASSWORD=your_password
```

---

## 🧪 Testing Without Email (Recommended First)

**Just test web search + database** (no keys):

```bash
streamlit run app.py
```

In UI:
1. **DO NOT** check "Send Email Notification"
2. ✅ Check "Include Web Search"
3. ✅ Check "Save Results to Database"
4. Enter query: "Machine learning frameworks"
5. Click Execute

**Results**:
- ✅ Search completes in 1-5 seconds
- ✅ Results show in cards
- ✅ Saved to database
- ✅ View in "Database Records" section

---

## 🧪 Testing With Email (Optional Second Step)

Once web search works, add email:

1. **Get Gmail App Password** (see above)
2. **Create `.env`** with SMTP credentials
3. **Restart Streamlit**:
   ```bash
   streamlit run app.py
   ```
4. **In UI**:
   - ✅ Check "Send Email Notification"
   - Enter email: `your_email@gmail.com`
   - Enter query: "Python asyncio"
   - Click Execute
5. **Check email** - should receive notification in <1 minute

---

## 🔑 What Each Key Does

| Key | Purpose | Required? | Example |
|-----|---------|-----------|---------|
| SMTP_HOST | Email server | No | smtp.gmail.com |
| SMTP_PORT | Email port | No | 587 |
| SMTP_USER | Email account | No | your_email@gmail.com |
| SMTP_PASSWORD | Email password | No | xxxx xxxx xxxx xxxx |
| DATABASE_PATH | SQLite location | No | data/agent.db |
| LOG_LEVEL | Logging verbosity | No | INFO |
| MAX_MEMORY_MB | Memory limit | No | 60 |

**Required for basic use**: NONE ✅

---

## ✅ Complete Test Scenario (5 minutes)

### Step 1: No Setup (2 min)

```bash
# No .env needed
streamlit run app.py
```

### Step 2: First Search (2 min)

```
Query: "Python async programming"
Mode: Parallel
Results: 5
Save to DB: ✅
Send Email: ☐ (unchecked)
Execute
```

**Expected**: Results in <5 seconds

### Step 3: View Database (1 min)

Click "🗄️ Database Records" section
See: Your search saved with timestamp

### Total Time: 5 minutes, 0 keys needed ✅

---

## 🆘 Troubleshooting

### Search not working?
- Check internet connection
- Try different query term
- DuckDuckGo may rate-limit (rare)

### Database not showing results?
- Ensure "Save Results to Database" is checked
- Run at least one search first
- Check that `data/agent.db` file exists

### Email not sending?
- Did you check "Send Email Notification"?
- Did you create `.env` file?
- Did you use correct Gmail App Password (not regular password)?
- Check spam folder
- Verify SMTP credentials in `.env`

### Getting "ModuleNotFoundError"?
```bash
pip install -r requirements.txt
```

### Streamlit not starting?
```bash
pip install streamlit --upgrade
streamlit run app.py
```

---

## 🎯 Quick Start (No Keys)

```bash
# 1. Install
pip install -r requirements.txt

# 2. Run (no .env needed)
streamlit run app.py

# 3. In browser:
#    - Query: "your search term"
#    - Mode: Parallel
#    - Execute
#    - See results in 2-5 seconds

# DONE! 🎉
```

---

## 🔒 Security Note

- Never commit `.env` file to git (.gitignore prevents this)
- Gmail App Password is safer than real password
- SMTP uses TLS encryption (secure)
- No API keys stored in code
- All credentials read from environment only

---

## 📊 Test Results Expected

After first run, you should see:

```
✅ Status: success
⏱️ Execution time: 450-1500ms
💾 Memory used: 4-5MB
📊 Tools executed: 2-3
🔍 Search results: 5 cards
🗄️ Database records: 1+ rows
```

If you see this → **Everything works!** ✅

---

**TL;DR**: 
- **No keys needed** to test basic search
- **Optional email setup** if you want notifications
- **Just run**: `streamlit run app.py`
