# 🚀 START HERE - GenAI Interview Assistant

Welcome! This is a complete, production-ready learning project. Follow this guide to get started in 5 minutes.

---

## ⚡ Quick Start (5 Minutes)

### Prerequisites Check
- ✅ Python 3.9+ installed? (`python --version`)
- ✅ Node.js 16+ installed? (`node --version`)
- ✅ PostgreSQL running? (`psql --version`)

### Step 1: Database Setup (2 min)
```bash
# Open PostgreSQL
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

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
# If you get sentence-transformers error, see WINDOWS_INSTALLATION_FIX.md
pip install -r requirements.txt

# If above fails, try:
# pip install -r requirements-simple.txt
# pip install sentence-transformers --no-build-isolation

# Run backend
python main.py
```

✅ Backend running at: http://localhost:8000

### Step 3: Frontend Setup (1 min)
```bash
cd frontend
npm install
npm run dev
```

✅ Frontend running at: http://localhost:3000

---

## 🧪 Test It (5 Minutes)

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
- Select any PDF file
- Click "Upload Resume"

### 5. Screen Resume
- Select the job from dropdown
- Click "Screen"
- **View Results:**
  - ✅ Similarity Score (0-100%)
  - ✅ Matched Skills
  - ✅ Missing Skills
  - ✅ Status (Eligible if >= 80%)

---

## 📚 Documentation

Read these in order:

1. **[README.md](./README.md)** - Project overview (5 min read)
2. **[QUICKSTART.md](./QUICKSTART.md)** - Quick start guide (5 min read)
3. **[SETUP_GUIDE.md](./SETUP_GUIDE.md)** - Detailed setup (10 min read)
4. **[ARCHITECTURE.md](./ARCHITECTURE.md)** - System design (15 min read)
5. **[CODE_WALKTHROUGH.md](./CODE_WALKTHROUGH.md)** - Code explanation (20 min read)
6. **[FAQ.md](./FAQ.md)** - Common questions (10 min read)

---

## 🎯 What You'll Learn

### AI/ML
- Embeddings and semantic similarity
- Vector operations
- NLP basics

### Backend
- FastAPI framework
- SQLAlchemy ORM
- JWT authentication
- RESTful API design

### Frontend
- Next.js framework
- React hooks
- API integration
- State management

### Database
- PostgreSQL
- Relational modeling
- SQL queries

### Full-Stack
- End-to-end workflows
- Authentication flow
- File handling
- Error handling

---

## 📁 Project Structure

```
interview-ai-app/
├── backend/                    # Python FastAPI
│   ├── agents/                 # AI screening logic
│   ├── routers/                # API endpoints
│   ├── main.py                 # App entry point
│   ├── models.py               # Database models
│   ├── auth.py                 # Authentication
│   └── requirements.txt        # Dependencies
├── frontend/                   # Next.js React
│   ├── pages/                  # Pages
│   ├── components/             # Components
│   ├── utils/                  # Utilities
│   ├── styles/                 # Styling
│   └── package.json            # Dependencies
├── uploads/                    # Resume storage
└── Documentation files         # Guides
```

---

## 🔄 How It Works

```
1. Candidate uploads resume (PDF)
   ↓
2. System extracts text from PDF
   ↓
3. System generates embeddings (AI)
   ↓
4. System calculates similarity with job description
   ↓
5. System extracts and matches skills
   ↓
6. System generates report
   ↓
7. If score >= 80% → Eligible for Interview
   If score < 80% → Rejected
```

---

## 🛠️ Troubleshooting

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
pip install -r requirements.txt
npm install
```

### "CORS error"
- Make sure backend is running on http://localhost:8000
- Make sure frontend is running on http://localhost:3000

---

## 🎓 Next Steps

### After Setup
1. ✅ Test the application (follow test workflow above)
2. ✅ Read the documentation
3. ✅ Explore the code
4. ✅ Modify and experiment

### Learning Path
1. Understand the architecture (ARCHITECTURE.md)
2. Understand each component (CODE_WALKTHROUGH.md)
3. Modify the code (add skills, change threshold, etc.)
4. Add new features (new fields, new endpoints, etc.)
5. Deploy to production

### Modifications to Try
1. Add new skills to the skill dictionary
2. Change the eligibility threshold (80% → 75%)
3. Add a new field to job descriptions
4. Add a new page
5. Change styling

---

## 📖 Key Concepts

### Embeddings
Text → Numbers (vectors) that capture meaning
```
"Python developer" → [0.123, -0.456, 0.789, ...]
```

### Cosine Similarity
Measure how similar two vectors are (0-1)
```
0 = completely different
1 = identical
```

### Screening Rule
```
IF similarity_score >= 80%
    status = "Eligible for Interview"
ELSE
    status = "Rejected"
```

---

## 🚀 API Endpoints

### Authentication
- `POST /auth/register` - Register user
- `POST /auth/login` - Login user

### Jobs
- `POST /jobs/create` - Create job
- `GET /jobs/` - Get jobs
- `GET /jobs/{id}` - Get job

### Resumes
- `POST /resumes/upload` - Upload resume
- `POST /resumes/screen` - Screen resume
- `GET /resumes/my-resumes` - Get resumes
- `GET /resumes/screening-results/{id}` - Get results

**API Docs**: http://localhost:8000/docs

---

## 💡 Pro Tips

1. **Use Incognito Windows** - Test with multiple users simultaneously
2. **Check Browser Console** - See API calls and errors (F12)
3. **Check Backend Logs** - See what's happening on backend
4. **Use API Docs** - Test endpoints at http://localhost:8000/docs
5. **Read Comments** - Code has detailed comments explaining each step

---

## 📞 Need Help?

1. **Setup Issues?** → Check SETUP_GUIDE.md
2. **Understanding Code?** → Check CODE_WALKTHROUGH.md
3. **Common Questions?** → Check FAQ.md
4. **System Design?** → Check ARCHITECTURE.md
5. **Quick Start?** → Check QUICKSTART.md

---

## ✨ What Makes This Special

✅ **Production-Ready** - Clean, modular, well-organized code
✅ **Learning-Focused** - Detailed comments and documentation
✅ **Complete** - Full-stack application with AI integration
✅ **Secure** - Bcrypt, JWT, CORS, SQL injection prevention
✅ **Scalable** - Stateless backend, database indexing
✅ **Well-Documented** - 7 comprehensive guides

---

## 🎯 Your Learning Journey

```
START HERE
    ↓
Read README.md (5 min)
    ↓
Follow QUICKSTART.md (5 min)
    ↓
Setup & Run (10 min)
    ↓
Test Application (5 min)
    ↓
Read ARCHITECTURE.md (15 min)
    ↓
Read CODE_WALKTHROUGH.md (20 min)
    ↓
Explore Code (30 min)
    ↓
Modify & Experiment (60+ min)
    ↓
Build New Features (unlimited)
```

---

## 🎓 Learning Outcomes

After completing this project, you'll understand:

- ✅ How to integrate AI/ML into web applications
- ✅ How to build full-stack applications
- ✅ How to design databases
- ✅ How to implement authentication
- ✅ How to build REST APIs
- ✅ How to create responsive UIs
- ✅ Production best practices

---

## 🚀 Ready to Start?

### Option 1: Quick Start (5 min)
Follow the "Quick Start" section above

### Option 2: Detailed Setup (15 min)
Read SETUP_GUIDE.md for detailed instructions

### Option 3: Learn First (30 min)
Read README.md and ARCHITECTURE.md first

---

## 📝 Remember

- This is a **learning project** - modify and experiment!
- All code is **well-commented** - read the comments
- Documentation is **comprehensive** - check the guides
- The code is **production-ready** - can be deployed
- You can **commercialize** this - it's your learning project

---

## 🎉 Let's Get Started!

1. ✅ Check prerequisites
2. ✅ Follow Quick Start (5 min)
3. ✅ Test the application
4. ✅ Read the documentation
5. ✅ Explore the code
6. ✅ Modify and learn

**Happy learning! 🚀**

---

## 📞 Quick Reference

| Need | File |
|------|------|
| Overview | README.md |
| Quick Setup | QUICKSTART.md |
| Detailed Setup | SETUP_GUIDE.md |
| System Design | ARCHITECTURE.md |
| Code Explanation | CODE_WALKTHROUGH.md |
| Common Questions | FAQ.md |
| File List | FILE_MANIFEST.md |
| Project Summary | PROJECT_SUMMARY.md |

---

**Start with the Quick Start section above, then read README.md!**

