# Quick Start Guide

## 5-Minute Setup

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL running

### Step 1: Database Setup (2 min)

```bash
# Connect to PostgreSQL
psql -U postgres

# Run these commands
CREATE DATABASE interview_ai;
\c interview_ai
CREATE EXTENSION IF NOT EXISTS vector;
\q
```

### Step 2: Backend Setup (2 min)

```bash
cd backend

# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Update .env with your PostgreSQL password
# Then run
python main.py
```

Backend running at: http://localhost:8000

### Step 3: Frontend Setup (1 min)

```bash
cd frontend
npm install
npm run dev
```

Frontend running at: http://localhost:3000

---

## Test Workflow

### 1. Create Recruiter Account
- Go to http://localhost:3000
- Click "Get Started as Recruiter"
- Register with any email/password

### 2. Create Job Description
- Login to recruiter dashboard
- Click "Create Job"
- Fill in:
  ```
  Title: Senior Python Developer
  Company: Tech Corp
  Description: Looking for Python expert with ML experience
  Skills: Python, Machine Learning, SQL, PostgreSQL
  ```
- Click "Create Job"

### 3. Create Candidate Account
- Open new incognito window
- Go to http://localhost:3000
- Click "Get Started as Candidate"
- Register with different email

### 4. Upload Resume
- Login to candidate dashboard
- Click "Upload Resume"
- Select any PDF file (or create a simple one with text like "Python SQL Machine Learning")
- Click "Upload Resume"

### 5. Screen Resume
- Select the job from dropdown
- Click "Screen"
- View results:
  - Similarity Score (0-100%)
  - Matched Skills
  - Missing Skills
  - Status (Eligible if >= 80%)

---

## API Testing with cURL

### Register
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123",
    "role": "interviewee"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

Response will include `access_token`. Use it for protected endpoints:

```bash
curl -X GET http://localhost:8000/jobs/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## Troubleshooting

### "Connection refused" (PostgreSQL)
```bash
# Start PostgreSQL
# Windows: pg_ctl -D "C:\Program Files\PostgreSQL\15\data" start
# macOS: brew services start postgresql
# Linux: sudo systemctl start postgresql
```

### "Port 8000 already in use"
```bash
# Kill process using port 8000
# Windows: netstat -ano | findstr :8000, then taskkill /PID <PID> /F
# macOS/Linux: lsof -i :8000, then kill -9 <PID>
```

### "Module not found"
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### "CORS error"
- Make sure backend is running on http://localhost:8000
- Make sure frontend is running on http://localhost:3000
- Check ALLOWED_ORIGINS in backend/config.py

---

## File Structure

```
interview-ai-app/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── config.py
│   ├── requirements.txt
│   ├── .env
│   ├── routers/
│   │   ├── auth_routes.py
│   │   ├── job_routes.py
│   │   └── resume_routes.py
│   └── agents/
│       └── resume_screening_agent.py
├── frontend/
│   ├── package.json
│   ├── next.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── .env.local
│   ├── pages/
│   │   ├── _app.js
│   │   ├── index.js
│   │   ├── login.js
│   │   ├── register.js
│   │   ├── interviewer/
│   │   │   └── dashboard.js
│   │   └── interviewee/
│   │       └── dashboard.js
│   ├── components/
│   │   ├── Navbar.js
│   │   └── ProtectedRoute.js
│   ├── utils/
│   │   ├── api.js
│   │   └── auth.js
│   └── styles/
│       └── globals.css
├── uploads/
├── SETUP_GUIDE.md
└── ARCHITECTURE.md
```

---

## Key Concepts

### Embeddings
- Convert text to numbers (vectors)
- Similar texts have similar vectors
- Used for semantic similarity

### Cosine Similarity
- Measure how similar two vectors are
- 0 = completely different
- 1 = identical
- Converted to percentage (0-100%)

### Screening Rule
- Score >= 80% → Eligible for Interview
- Score < 80% → Rejected

### Skill Matching
- Extract skills from resume
- Compare with required skills
- Show matched and missing skills

---

## Next Steps

1. Explore the code and understand each component
2. Modify the skill dictionary in resume_screening_agent.py
3. Add more features (e.g., experience level matching)
4. Deploy to production (AWS, Heroku, etc.)
5. Build Phase 2 (AI Interview Agent)

---

## Resources

- FastAPI: https://fastapi.tiangolo.com/
- Next.js: https://nextjs.org/
- Sentence Transformers: https://www.sbert.net/
- PostgreSQL: https://www.postgresql.org/
- pgvector: https://pgvector.readthedocs.io/

