# GenAI Interview Assistant - Resume Screening System

A production-style learning project that uses AI embeddings and semantic similarity to screen resumes against job descriptions.

## 🎯 Project Overview

This application demonstrates:
- **AI/ML Integration**: Semantic similarity using sentence transformers
- **Full-Stack Development**: React frontend + FastAPI backend
- **Database Design**: PostgreSQL with relational modeling
- **Authentication**: JWT-based user authentication
- **File Processing**: PDF parsing and text extraction
- **Production Architecture**: Clean code, modular design, environment configuration

## ✨ Features

### For Recruiters (Interviewers)
- ✅ Create job descriptions with required skills
- ✅ View all created job postings
- ✅ See candidate screening results

### For Candidates (Interviewees)
- ✅ Upload resume (PDF)
- ✅ Screen resume against job descriptions
- ✅ Get AI-powered similarity score (0-100%)
- ✅ View matched and missing skills
- ✅ Get detailed screening report
- ✅ See eligibility status (Eligible if >= 70%)

## 🏗️ Architecture

```
Frontend (Next.js)
    ↓ HTTP/REST
Backend (FastAPI)
    ├── Routes (Auth, Jobs, Resumes)
    ├── AI Agent (Resume Screening)
    └── Database (PostgreSQL)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL 12+

### 1. Database Setup
```bash
psql -U postgres
CREATE DATABASE interview_ai;
\c interview_ai
CREATE EXTENSION IF NOT EXISTS vector;
\q
```

### 2. Backend Setup
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python main.py
```

Backend: http://localhost:8000

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:3000

## 📚 Documentation

- **[QUICKSTART.md](./QUICKSTART.md)** - 5-minute setup guide
- **[SETUP_GUIDE.md](./SETUP_GUIDE.md)** - Detailed setup instructions
- **[ARCHITECTURE.md](./ARCHITECTURE.md)** - System design and learning guide

## 🔄 Resume Screening Pipeline

```
1. Upload Resume (PDF)
   ↓
2. Extract Text from PDF
   ↓
3. Clean & Normalize Text
   ↓
4. Generate Embeddings (sentence-transformers)
   ↓
5. Calculate Cosine Similarity
   ↓
6. Extract Skills (Resume vs JD)
   ↓
7. Generate Report
   ↓
8. Determine Status (Eligible/Rejected)
   ↓
9. Store Results in Database
```

## 🧠 AI Screening Logic

### Embeddings
- Uses `all-MiniLM-L6-v2` model (lightweight, fast)
- Converts text to 384-dimensional vectors
- Captures semantic meaning

### Similarity Calculation
- Cosine similarity between resume and JD embeddings
- Result: 0 (different) to 1 (identical)
- Converted to percentage (0-100%)

### Skill Matching
- Extracts skills from resume text
- Compares with required skills from JD
- Shows matched and missing skills

### Screening Rule
```
IF similarity_score >= 70%
    status = "Eligible for Interview"
ELSE
    status = "Rejected"
```

## 📁 Project Structure

```
interview-ai-app/
├── backend/
│   ├── main.py                      # FastAPI app
│   ├── database.py                  # DB connection
│   ├── models.py                    # SQLAlchemy models
│   ├── schemas.py                   # Pydantic schemas
│   ├── auth.py                      # JWT & password
│   ├── config.py                    # Configuration
│   ├── requirements.txt             # Dependencies
│   ├── .env                         # Environment variables
│   ├── routers/
│   │   ├── auth_routes.py           # Auth endpoints
│   │   ├── job_routes.py            # Job endpoints
│   │   └── resume_routes.py         # Resume endpoints
│   └── agents/
│       └── resume_screening_agent.py # AI screening logic
├── frontend/
│   ├── pages/
│   │   ├── _app.js                  # App wrapper
│   │   ├── index.js                 # Landing page
│   │   ├── login.js                 # Login page
│   │   ├── register.js              # Registration page
│   │   ├── interviewer/
│   │   │   └── dashboard.js         # Recruiter dashboard
│   │   └── interviewee/
│   │       └── dashboard.js         # Candidate dashboard
│   ├── components/
│   │   ├── Navbar.js                # Navigation
│   │   └── ProtectedRoute.js        # Route protection
│   ├── utils/
│   │   ├── api.js                   # API client
│   │   └── auth.js                  # Auth utilities
│   ├── styles/
│   │   └── globals.css              # Global styles
│   ├── package.json
│   ├── next.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   └── .env.local
├── uploads/                         # Resume storage
├── QUICKSTART.md                    # Quick start guide
├── SETUP_GUIDE.md                   # Detailed setup
└── ARCHITECTURE.md                  # Architecture guide
```

## 🔌 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token

### Job Descriptions
- `POST /jobs/create` - Create job description
- `GET /jobs/` - Get all jobs
- `GET /jobs/{job_id}` - Get specific job

### Resumes
- `POST /resumes/upload` - Upload resume PDF
- `POST /resumes/screen` - Screen resume against JD
- `GET /resumes/my-resumes` - Get user's resumes
- `GET /resumes/screening-results/{resume_id}` - Get results

## 🛠️ Technology Stack

### Backend
- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **PostgreSQL** - Database
- **sentence-transformers** - Embeddings
- **PyPDF2** - PDF parsing
- **python-jose** - JWT tokens
- **passlib** - Password hashing

### Frontend
- **Next.js** - React framework
- **TailwindCSS** - Styling
- **Axios** - HTTP client
- **js-cookie** - Cookie management

### Database
- **PostgreSQL** - Relational database
- **pgvector** - Vector storage (for future use)

## 📊 Database Schema

### Users
```sql
id, name, email, password_hash, role, created_at
```

### Job Descriptions
```sql
id, user_id, title, company, description, required_skills, created_at
```

### Resumes
```sql
id, user_id, file_path, extracted_text, created_at
```

### Screening Results
```sql
id, resume_id, jd_id, similarity_score, matched_skills, 
missing_skills, report, status, created_at
```

## 🔐 Security Features

- ✅ Password hashing with bcrypt
- ✅ JWT token authentication
- ✅ Role-based access control
- ✅ SQL injection prevention (SQLAlchemy ORM)
- ✅ CORS protection
- ✅ File upload validation
- ✅ Secure file storage

## 📈 Performance

- Lightweight embedding model (22MB)
- Fast inference (~100ms per resume)
- Efficient cosine similarity calculation
- Database indexing on key fields
- Stateless backend (scalable)

## 🎓 Learning Outcomes

By studying this project, you'll learn:

1. **AI/ML Concepts**
   - Embeddings and semantic similarity
   - Vector operations
   - NLP basics

2. **Backend Development**
   - FastAPI framework
   - SQLAlchemy ORM
   - JWT authentication
   - RESTful API design

3. **Frontend Development**
   - Next.js framework
   - React hooks
   - API integration
   - State management

4. **Database Design**
   - Relational modeling
   - PostgreSQL
   - SQL queries

5. **Full-Stack Integration**
   - End-to-end workflows
   - Authentication flow
   - File handling
   - Error handling

6. **Production Practices**
   - Environment configuration
   - Error handling
   - Security best practices
   - Code organization

## 🚀 Future Enhancements

### Phase 2: AI Interview Agent
- Conduct live video interviews
- Ask follow-up questions
- Evaluate responses

### Phase 3: Interview Feedback
- Analyze interview performance
- Generate feedback reports
- Score responses

### Phase 4: Candidate Ranking
- Compare multiple candidates
- Rank by overall fit
- Generate comparison reports

### Phase 5: Admin Dashboard
- Analytics and reporting
- User management
- System monitoring

## 🐛 Troubleshooting

### PostgreSQL Connection Error
```bash
# Start PostgreSQL
# Windows: pg_ctl -D "C:\Program Files\PostgreSQL\15\data" start
# macOS: brew services start postgresql
# Linux: sudo systemctl start postgresql
```

### Port Already in Use
```bash
# Kill process using port
# Windows: netstat -ano | findstr :8000, taskkill /PID <PID> /F
# macOS/Linux: lsof -i :8000, kill -9 <PID>
```

### Module Not Found
```bash
pip install -r requirements.txt
```

## 📖 Resources

- **FastAPI**: https://fastapi.tiangolo.com/
- **Next.js**: https://nextjs.org/
- **Sentence Transformers**: https://www.sbert.net/
- **PostgreSQL**: https://www.postgresql.org/
- **pgvector**: https://pgvector.readthedocs.io/

## 📝 License

This is a learning project. Feel free to use and modify for educational purposes.

## 🤝 Contributing

This is a learning project. Suggestions and improvements are welcome!

---

**Start with [QUICKSTART.md](./QUICKSTART.md) for a 5-minute setup!**

