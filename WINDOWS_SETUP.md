# Windows Setup Guide

## Quick Setup (Automated)

### Backend Setup
```bash
cd backend
setup.bat
python main.py
```

### Frontend Setup
```bash
cd frontend
setup.bat
npm run dev
```

---

## Manual Setup

### Prerequisites
- Python 3.9+ (https://www.python.org/downloads/)
- Node.js 16+ (https://nodejs.org/)
- PostgreSQL 12+ (https://www.postgresql.org/download/windows/)
- Git (https://git-scm.com/download/win)

### Step 1: Database Setup

1. Open Command Prompt or PowerShell
2. Connect to PostgreSQL:
```bash
psql -U postgres
```

3. Run these commands:
```sql
CREATE DATABASE interview_ai;
\c interview_ai
CREATE EXTENSION IF NOT EXISTS vector;
\q
```

### Step 2: Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# If sentence-transformers fails, try:
pip install -r requirements-simple.txt
pip install sentence-transformers --no-build-isolation

# Run backend
python main.py
```

Backend will run at: http://localhost:8000

### Step 3: Frontend Setup (New Terminal)

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Run frontend
npm run dev
```

Frontend will run at: http://localhost:3000

---

## Troubleshooting

### Python Not Found
```bash
# Check if Python is installed
python --version

# If not found, add Python to PATH:
# 1. Open Environment Variables (Win+X → System)
# 2. Click "Environment Variables"
# 3. Add Python installation path to PATH
# 4. Restart terminal
```

### Virtual Environment Issues
```bash
# Delete and recreate
rmdir /s venv
python -m venv venv
venv\Scripts\activate
```

### sentence-transformers Build Error
See: WINDOWS_INSTALLATION_FIX.md

### PostgreSQL Connection Error
```bash
# Start PostgreSQL service
# 1. Open Services (services.msc)
# 2. Find "PostgreSQL"
# 3. Right-click → Start

# Or use command:
pg_ctl -D "C:\Program Files\PostgreSQL\15\data" start
```

### Port Already in Use
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill process (replace PID with actual number)
taskkill /PID <PID> /F

# For port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### npm Install Fails
```bash
# Clear npm cache
npm cache clean --force

# Try again
npm install
```

---

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://postgres:password@localhost:5432/interview_ai
SECRET_KEY=your-secret-key-here
UPLOAD_DIR=./uploads
EMBEDDING_MODEL=all-MiniLM-L6-v2
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## Verify Installation

### Backend
```bash
# In backend directory with venv activated
python -c "import fastapi; print('FastAPI OK')"
python -c "import sqlalchemy; print('SQLAlchemy OK')"
python -c "from sentence_transformers import SentenceTransformer; print('Sentence Transformers OK')"
```

### Frontend
```bash
# In frontend directory
npm list react
npm list next
```

---

## Running the Application

### Terminal 1 - Backend
```bash
cd backend
venv\Scripts\activate
python main.py
```

### Terminal 2 - Frontend
```bash
cd frontend
npm run dev
```

### Terminal 3 - Optional (Database)
```bash
psql -U postgres -d interview_ai
```

---

## Common Commands

### Backend
```bash
# Activate virtual environment
venv\Scripts\activate

# Deactivate virtual environment
deactivate

# Install new package
pip install package-name

# Freeze dependencies
pip freeze > requirements.txt

# Run backend
python main.py

# Run with debug
python -m uvicorn main:app --reload
```

### Frontend
```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Run linter
npm run lint
```

### Database
```bash
# Connect to database
psql -U postgres -d interview_ai

# List databases
\l

# List tables
\dt

# View table structure
\d table_name

# Exit
\q
```

---

## Performance Tips

1. **Use SSD** - Faster file operations
2. **Close Unnecessary Apps** - Free up RAM
3. **Use WSL2** - Better performance than native Windows
4. **Increase Virtual Memory** - If running out of RAM

---

## WSL2 Alternative (Advanced)

If Windows installation is problematic, use WSL2:

1. Install WSL2: https://docs.microsoft.com/en-us/windows/wsl/install
2. Install Ubuntu: `wsl --install -d Ubuntu`
3. Install Python: `sudo apt-get install python3.11 python3-pip`
4. Install Node.js: `curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash - && sudo apt-get install -y nodejs`
5. Install PostgreSQL: `sudo apt-get install postgresql postgresql-contrib`
6. Follow Linux setup instructions

---

## Docker Alternative

If all else fails, use Docker:

1. Install Docker Desktop: https://www.docker.com/products/docker-desktop
2. Create Dockerfile in project root
3. Run: `docker-compose up`

---

## Getting Help

1. Check WINDOWS_INSTALLATION_FIX.md
2. Check FAQ.md
3. Check SETUP_GUIDE.md
4. Check error messages carefully
5. Search online for specific error

---

## Next Steps

After successful setup:
1. Go to http://localhost:3000
2. Follow test workflow in START_HERE.md
3. Read documentation
4. Explore code
5. Modify and learn

---

**Happy coding on Windows! 🚀**

