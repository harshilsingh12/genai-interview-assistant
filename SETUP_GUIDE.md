# GenAI Interview Assistant - Setup Guide

## Prerequisites

- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- Git

---

## DATABASE SETUP

### 1. Install PostgreSQL

**Windows:**
- Download from: https://www.postgresql.org/download/windows/
- Run installer and remember the password for `postgres` user
- Default port: 5432

**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

**Linux (Ubuntu):**
```bash
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib
sudo systemctl start postgresql
```

### 2. Create Database and Enable pgvector

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE interview_ai;

# Connect to the new database
\c interview_ai

# Install pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

# Verify installation
\dx

# Exit
\q
```

### 3. Update Database URL

Edit `backend/.env`:
```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/interview_ai
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

---

## BACKEND SETUP

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI: Web framework
- SQLAlchemy: ORM
- sentence-transformers: Embedding model
- PyPDF2: PDF parsing
- psycopg2: PostgreSQL driver
- python-jose: JWT tokens
- passlib: Password hashing

### 4. Initialize Database

```bash
python -c "from database import init_db; init_db()"
```

This creates all tables in PostgreSQL.

### 5. Run Backend Server

```bash
python main.py
```

Server will start at: http://localhost:8000

API documentation available at: http://localhost:8000/docs

---

## FRONTEND SETUP

### 1. Navigate to Frontend Directory

```bash
cd frontend
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Run Development Server

```bash
npm run dev
```

Frontend will start at: http://localhost:3000

---

## TESTING THE APPLICATION

### 1. Register as Recruiter

- Go to http://localhost:3000
- Click "Get Started as Recruiter"
- Fill in details and select "Recruiter" role
- Click Register

### 2. Create Job Description

- Login with recruiter account
- Click "Create Job"
- Fill in:
  - Job Title: "Senior Python Developer"
  - Company: "Tech Corp"
  - Description: "Looking for experienced Python developer with ML background..."
  - Required Skills: "Python, Machine Learning, SQL, PostgreSQL"
- Click "Create Job"

### 3. Register as Candidate

- Open new incognito window
- Go to http://localhost:3000
- Click "Get Started as Candidate"
- Fill in details and select "Candidate" role
- Click Register

### 4. Upload Resume

- Login with candidate account
- Click "Upload Resume"
- Select a PDF resume file
- Click "Upload Resume"

### 5. Screen Resume

- Select the job description from dropdown
- Click "Screen"
- View results:
  - Similarity Score
  - Matched Skills
  - Missing Skills
  - Full Report
  - Status (Eligible/Rejected based on 80% threshold)

---

## API ENDPOINTS

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token

### Job Descriptions (Recruiter)
- `POST /jobs/create` - Create job description
- `GET /jobs/` - Get all jobs created by user
- `GET /jobs/{job_id}` - Get specific job

### Resumes (Candidate)
- `POST /resumes/upload` - Upload resume PDF
- `POST /resumes/screen` - Screen resume against JD
- `GET /resumes/my-resumes` - Get all user's resumes
- `GET /resumes/screening-results/{resume_id}` - Get screening results

---

## TROUBLESHOOTING

### PostgreSQL Connection Error
```
Error: could not connect to server: Connection refused
```
**Solution:** Make sure PostgreSQL is running
```bash
# Windows
pg_ctl -D "C:\Program Files\PostgreSQL\15\data" start

# macOS
brew services start postgresql

# Linux
sudo systemctl start postgresql
```

### Port Already in Use
```
Error: Address already in use
```
**Solution:** Change port in main.py or kill process using port
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :8000
kill -9 <PID>
```

### Module Not Found
```
ModuleNotFoundError: No module named 'sentence_transformers'
```
**Solution:** Reinstall dependencies
```bash
pip install -r requirements.txt
```

### CORS Error
If frontend can't connect to backend, check:
1. Backend is running on http://localhost:8000
2. Frontend is running on http://localhost:3000
3. CORS is enabled in main.py

---

## PROJECT STRUCTURE

```
interview-ai-app/
├── backend/
│   ├── main.py                 # FastAPI app
│   ├── database.py             # DB connection
│   ├── models.py               # SQLAlchemy models
│   ├── schemas.py              # Pydantic schemas
│   ├── auth.py                 # JWT & password
│   ├── config.py               # Configuration
│   ├── requirements.txt        # Dependencies
│   ├── routers/
│   │   ├── auth_routes.py
│   │   ├── job_routes.py
│   │   └── resume_routes.py
│   └── agents/
│       └── resume_screening_agent.py
├── frontend/
│   ├── pages/
│   │   ├── index.js
│   │   ├── login.js
│   │   ├── register.js
│   │   ├── interviewer/dashboard.js
│   │   └── interviewee/dashboard.js
│   ├── components/
│   │   ├── Navbar.js
│   │   └── ProtectedRoute.js
│   ├── utils/
│   │   ├── api.js
│   │   └── auth.js
│   ├── styles/
│   │   └── globals.css
│   └── package.json
└── uploads/                    # Resume storage
```

---

## NEXT STEPS

This is Phase 1 (Resume Screening Agent). Future phases could include:

- **Phase 2:** AI Interview Agent (conduct live interviews)
- **Phase 3:** Interview Feedback Agent (analyze responses)
- **Phase 4:** Candidate Ranking Agent (compare candidates)
- **Phase 5:** Admin Dashboard (analytics and reporting)

---

## LEARNING RESOURCES

### Embeddings & Vector Similarity
- https://www.sbert.net/ - Sentence Transformers
- https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html

### FastAPI
- https://fastapi.tiangolo.com/

### Next.js
- https://nextjs.org/docs

### PostgreSQL & pgvector
- https://pgvector.readthedocs.io/
- https://www.postgresql.org/docs/

---

## Support

For issues or questions, refer to the documentation or check the logs:

**Backend logs:** Check console output when running `python main.py`
**Frontend logs:** Check browser console (F12)
**Database logs:** Check PostgreSQL logs

