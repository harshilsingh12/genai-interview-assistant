# Application Management Guide

## 🚀 Starting the Application

### Terminal 1: Backend
```bash
cd backend
python main.py
```

**Expected Output:**
```
INFO:     Started server process [XXXX]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Terminal 2: Frontend
```bash
cd frontend
npm run dev
```

**Expected Output:**
```
ready - started server on 0.0.0.0:3000, url: http://localhost:3000
```

---

## 🛑 Stopping the Application

### Method 1: Keyboard Shortcut
In each terminal, press: **Ctrl + C**

### Method 2: Kill Process (if stuck)

**Find process using port 8000:**
```bash
netstat -ano | findstr :8000
```

**Kill the process:**
```bash
taskkill /PID <PID> /F
```

**Find process using port 3000:**
```bash
netstat -ano | findstr :3000
```

**Kill the process:**
```bash
taskkill /PID <PID> /F
```

---

## ⚠️ Port Already in Use

### Error Message
```
ERROR: [Errno 10048] error while attempting to bind on address ('0.0.0.0', 8000): 
only one usage of each socket address (protocol/network address/port) is normally permitted
```

### Solution

**Step 1: Find the process**
```bash
netstat -ano | findstr :8000
```

**Step 2: Kill the process**
```bash
taskkill /PID <PID> /F
```

**Step 3: Restart backend**
```bash
python main.py
```

---

## 🔄 Restarting the Application

### Quick Restart
1. Stop both terminals (Ctrl + C)
2. Wait 2 seconds
3. Start backend: `python main.py`
4. Start frontend: `npm run dev`

### Hard Restart (if stuck)
```bash
# Kill all Python processes
taskkill /F /IM python.exe

# Kill all Node processes
taskkill /F /IM node.exe

# Wait 2 seconds, then restart
```

---

## 🧪 Testing the Application

### Test Backend
```bash
# In backend directory
python test_groq_screening.py
```

**Expected Output:**
```
Similarity Score: 100.0%
Status: Eligible for Interview
Matched Skills: python, react, postgresql, docker, aws, fastapi, typescript, kubernetes
```

### Test API Endpoints
```bash
# Create job description
curl -X POST http://localhost:8000/jobs/create \
  -H "Content-Type: application/json" \
  -d '{"title":"Dev","company":"Corp","description":"...","required_skills":["Python","React"]}'

# Get all jobs
curl http://localhost:8000/jobs/

# Get my resumes
curl http://localhost:8000/resumes/my-resumes
```

### Test Frontend
Open browser: http://localhost:3000

---

## 📊 Checking Application Status

### Backend Status
```bash
# Check if port 8000 is in use
netstat -ano | findstr :8000

# If output shows LISTENING, backend is running
```

### Frontend Status
```bash
# Check if port 3000 is in use
netstat -ano | findstr :3000

# If output shows LISTENING, frontend is running
```

---

## 🔧 Troubleshooting

### Issue: Backend won't start
**Solution:**
1. Check if port 8000 is in use: `netstat -ano | findstr :8000`
2. Kill the process: `taskkill /PID <PID> /F`
3. Restart: `python main.py`

### Issue: Frontend won't start
**Solution:**
1. Check if port 3000 is in use: `netstat -ano | findstr :3000`
2. Kill the process: `taskkill /PID <PID> /F`
3. Restart: `npm run dev`

### Issue: GROQ_API_KEY error
**Solution:**
1. Check `.env` file has: `GROQ_API_KEY=your_key`
2. Restart backend: `python main.py`

### Issue: Database connection error
**Solution:**
1. Verify PostgreSQL is running
2. Check DATABASE_URL in `.env`
3. Restart backend: `python main.py`

### Issue: Module not found
**Solution:**
1. Reinstall dependencies: `pip install -r requirements.txt`
2. Restart backend: `python main.py`

---

## 📝 Common Commands

### Backend Commands
```bash
# Start backend
cd backend && python main.py

# Run tests
cd backend && python test_groq_screening.py

# Install dependencies
cd backend && pip install -r requirements.txt

# Check Python version
python --version

# Check pip version
pip --version
```

### Frontend Commands
```bash
# Start frontend
cd frontend && npm run dev

# Build frontend
cd frontend && npm run build

# Install dependencies
cd frontend && npm install

# Check Node version
node --version

# Check npm version
npm --version
```

### Database Commands
```bash
# Connect to PostgreSQL
psql -U postgres -d interview_ai

# List databases
\l

# List tables
\dt

# Exit
\q
```

---

## 🔐 Environment Setup

### Backend (.env)
```
DATABASE_URL=postgresql://postgres:password@localhost:5432/interview_ai
GROQ_API_KEY=your_api_key_here
SECRET_KEY=your-secret-key-change-in-production
UPLOAD_DIR=./uploads
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 📊 Port Reference

| Service | Port | URL |
|---------|------|-----|
| Backend (FastAPI) | 8000 | http://localhost:8000 |
| Frontend (Next.js) | 3000 | http://localhost:3000 |
| PostgreSQL | 5432 | localhost:5432 |

---

## 🎯 Quick Reference

### Start Everything
```bash
# Terminal 1
cd backend && python main.py

# Terminal 2
cd frontend && npm run dev
```

### Stop Everything
```bash
# In each terminal: Ctrl + C
```

### Restart Everything
```bash
# Kill all processes
taskkill /F /IM python.exe
taskkill /F /IM node.exe

# Wait 2 seconds, then start
cd backend && python main.py
cd frontend && npm run dev
```

### Test Everything
```bash
# Backend test
cd backend && python test_groq_screening.py

# Frontend test
Open http://localhost:3000 in browser
```

---

## 📞 Support

For issues:
1. Check error message carefully
2. Review troubleshooting section
3. Check logs in terminal
4. Verify environment variables
5. Restart application

---

**Last Updated:** 2025-03-10
**Version:** 1.0
