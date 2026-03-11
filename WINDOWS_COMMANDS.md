# Windows - Copy & Paste Commands

## Step 1: Fix the Installation Error

Open PowerShell in the backend folder and run these commands one by one:

```powershell
pip cache purge
```

```powershell
python -m pip install --upgrade pip
```

```powershell
pip install --only-binary :all: sentence-transformers
```

If the above works, skip to Step 3.

If it fails, run this instead:

```powershell
pip install -r requirements-simple.txt
```

Then:

```powershell
pip install sentence-transformers --no-build-isolation
```

---

## Step 2: Verify Installation

```powershell
python -c "from sentence_transformers import SentenceTransformer; print('Success!')"
```

Should print: `Success!`

---

## Step 3: Run Backend

```powershell
python main.py
```

You should see:
```
Uvicorn running on http://127.0.0.1:8000
```

---

## Step 4: Run Frontend (New Terminal)

```powershell
cd frontend
npm install
npm run dev
```

You should see:
```
ready - started server on 0.0.0.0:3000
```

---

## Step 5: Access Application

Open browser and go to:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

---

## If You Get Errors

### Error: "sentence-transformers" still fails

Try this:

```powershell
pip uninstall torch -y
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install sentence-transformers
```

### Error: "Port 8000 already in use"

```powershell
netstat -ano | findstr :8000
taskkill /PID <replace-with-number> /F
```

### Error: "PostgreSQL connection refused"

Start PostgreSQL:

```powershell
pg_ctl -D "C:\Program Files\PostgreSQL\15\data" start
```

### Error: "Module not found"

```powershell
pip install -r requirements.txt
```

---

## Automated Setup (Easiest)

Instead of manual steps, just run:

```powershell
cd backend
setup.bat
python main.py
```

---

## Complete Fresh Start

If everything is broken, start fresh:

```powershell
# Delete virtual environment
rmdir /s venv

# Create new one
python -m venv venv

# Activate
venv\Scripts\activate

# Clear pip cache
pip cache purge

# Upgrade pip
python -m pip install --upgrade pip

# Install simple requirements
pip install -r requirements-simple.txt

# Install sentence-transformers
pip install sentence-transformers --no-build-isolation

# Run
python main.py
```

---

## Quick Reference

| Task | Command |
|------|---------|
| Activate venv | `venv\Scripts\activate` |
| Deactivate venv | `deactivate` |
| Install deps | `pip install -r requirements.txt` |
| Run backend | `python main.py` |
| Run frontend | `npm run dev` |
| Clear pip cache | `pip cache purge` |
| Check Python | `python --version` |
| Check Node | `node --version` |

---

## Still Having Issues?

1. Read: WINDOWS_INSTALLATION_FIX.md
2. Read: WINDOWS_SETUP.md
3. Read: FAQ.md
4. Check: START_HERE.md

---

**Copy & paste the commands above. They should work! 🚀**

