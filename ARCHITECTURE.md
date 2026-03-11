# GenAI Interview Assistant - Architecture & Learning Guide

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        FRONTEND (Next.js)                        │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Pages: Login, Register, Dashboards                      │   │
│  │  Components: Navbar, ProtectedRoute                      │   │
│  │  Utils: API Client, Auth Management                      │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              ↓ HTTP/REST
┌─────────────────────────────────────────────────────────────────┐
│                      BACKEND (FastAPI)                           │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Routes:                                                 │   │
│  │  • auth_routes.py (Register, Login)                      │   │
│  │  • job_routes.py (Create/Get Jobs)                       │   │
│  │  • resume_routes.py (Upload, Screen)                     │   │
│  └──────────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  AI Agent:                                               │   │
│  │  • resume_screening_agent.py                             │   │
│  │    - PDF extraction                                      │   │
│  │    - Text cleaning                                       │   │
│  │    - Embedding generation                                │   │
│  │    - Similarity calculation                              │   │
│  │    - Skill extraction                                    │   │
│  │    - Report generation                                   │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              ↓ SQL
┌─────────────────────────────────────────────────────────────────┐
│                   DATABASE (PostgreSQL)                          │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Tables:                                                 │   │
│  │  • users (id, name, email, password_hash, role)          │   │
│  │  • job_descriptions (id, title, company, description)    │   │
│  │  • resumes (id, user_id, file_path, extracted_text)      │   │
│  │  • screening_results (id, resume_id, jd_id, score...)    │   │
│  └──────────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Extensions:                                             │   │
│  │  • pgvector (for future vector storage)                  │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

## Resume Screening Pipeline (AI Agent)

### Step-by-Step Flow

```
1. USER UPLOADS RESUME (PDF)
   ↓
2. EXTRACT TEXT FROM PDF
   • Uses PyPDF2 to read PDF pages
   • Concatenates all text
   ↓
3. CLEAN TEXT
   • Convert to lowercase
   • Remove extra whitespace
   • Remove special characters
   ↓
4. GENERATE EMBEDDINGS
   • Resume text → embedding vector (384 dimensions)
   • JD text → embedding vector (384 dimensions)
   • Uses sentence-transformers (all-MiniLM-L6-v2)
   ↓
5. CALCULATE COSINE SIMILARITY
   • Compare resume embedding with JD embedding
   • Result: 0.0 to 1.0 (converted to 0-100%)
   ↓
6. EXTRACT SKILLS
   • Match resume text against skill dictionary
   • Match JD required skills
   • Find matched and missing skills
   ↓
7. GENERATE REPORT
   • Similarity score
   • Matched skills list
   • Missing skills list
   • Recommendation
   ↓
8. DETERMINE STATUS
   • IF score >= 80% → "Eligible for Interview"
   • ELSE → "Rejected"
   ↓
9. STORE RESULTS IN DATABASE
   • Save screening result
   • Store for future reference
```

---

## Key Components Explained

### 1. Embedding Model (sentence-transformers)

**What it does:**
- Converts text into numerical vectors (384 dimensions)
- Captures semantic meaning of text
- Similar texts have similar embeddings

**Why all-MiniLM-L6-v2:**
- Lightweight (22MB)
- Fast inference
- Good accuracy for semantic similarity
- Free and open-source

**Example:**
```
Resume: "I have 5 years of Python and Machine Learning experience"
Embedding: [0.123, -0.456, 0.789, ..., 0.234]  (384 values)

JD: "Looking for Python developer with ML background"
Embedding: [0.125, -0.450, 0.785, ..., 0.240]  (384 values)

Cosine Similarity: 0.92 (92% match)
```

### 2. Cosine Similarity

**Formula:**
```
similarity = (A · B) / (||A|| × ||B||)

Where:
- A · B = dot product of vectors
- ||A|| = magnitude of vector A
- ||B|| = magnitude of vector B

Result: 0 (completely different) to 1 (identical)
```

**Why cosine similarity:**
- Measures angle between vectors
- Ignores magnitude (only direction matters)
- Perfect for comparing text embeddings
- Computationally efficient

### 3. Skill Extraction

**Process:**
1. Create dictionary of common technical skills
2. Search for each skill in resume text
3. Use word boundaries to avoid partial matches
4. Return list of found skills

**Example:**
```
Resume text: "Proficient in Python, SQL, and PostgreSQL..."
Skills found: ["python", "sql", "postgresql"]

JD required: ["python", "machine learning", "sql", "postgresql"]
Matched: ["python", "sql", "postgresql"]
Missing: ["machine learning"]
```

---

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL,  -- 'interviewer' or 'interviewee'
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Job Descriptions Table
```sql
CREATE TABLE job_descriptions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER FOREIGN KEY REFERENCES users(id),
    title VARCHAR(255) NOT NULL,
    company VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    required_skills JSON NOT NULL,  -- ["Python", "SQL", ...]
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Resumes Table
```sql
CREATE TABLE resumes (
    id SERIAL PRIMARY KEY,
    user_id INTEGER FOREIGN KEY REFERENCES users(id),
    file_path VARCHAR(500) NOT NULL,
    extracted_text TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Screening Results Table
```sql
CREATE TABLE screening_results (
    id SERIAL PRIMARY KEY,
    resume_id INTEGER FOREIGN KEY REFERENCES resumes(id),
    jd_id INTEGER FOREIGN KEY REFERENCES job_descriptions(id),
    similarity_score FLOAT NOT NULL,  -- 0-100
    matched_skills JSON NOT NULL,     -- ["Python", "SQL"]
    missing_skills JSON NOT NULL,     -- ["ML", "PostgreSQL"]
    report TEXT NOT NULL,             -- Full report
    status VARCHAR(50) NOT NULL,      -- "Eligible" or "Rejected"
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## Authentication Flow

### Registration
```
User fills form → POST /auth/register
                    ↓
            Validate email unique
                    ↓
            Hash password (bcrypt)
                    ↓
            Store in database
                    ↓
            Return user info
```

### Login
```
User enters credentials → POST /auth/login
                            ↓
                    Find user by email
                            ↓
                    Verify password hash
                            ↓
                    Create JWT token
                            ↓
                    Return token + user info
```

### Protected Routes
```
Request with token → Check Authorization header
                            ↓
                    Verify JWT signature
                            ↓
                    Extract user_id from token
                            ↓
                    Allow/Deny access
```

---

## API Request/Response Examples

### Register
```bash
POST /auth/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "secure123",
  "role": "interviewee"
}

Response:
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "role": "interviewee",
  "created_at": "2024-01-15T10:30:00"
}
```

### Create Job
```bash
POST /jobs/create
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "Senior Python Developer",
  "company": "Tech Corp",
  "description": "Looking for experienced Python developer...",
  "required_skills": ["Python", "Machine Learning", "SQL"]
}

Response:
{
  "id": 1,
  "title": "Senior Python Developer",
  "company": "Tech Corp",
  "description": "Looking for experienced Python developer...",
  "required_skills": ["Python", "Machine Learning", "SQL"],
  "created_at": "2024-01-15T10:30:00"
}
```

### Upload Resume
```bash
POST /resumes/upload
Authorization: Bearer <token>
Content-Type: multipart/form-data

file: <resume.pdf>

Response:
{
  "id": 1,
  "file_path": "./uploads/1_20240115_103000_resume.pdf",
  "created_at": "2024-01-15T10:30:00"
}
```

### Screen Resume
```bash
POST /resumes/screen
Authorization: Bearer <token>
Content-Type: application/json

{
  "resume_id": 1,
  "jd_id": 1
}

Response:
{
  "id": 1,
  "similarity_score": 84.5,
  "matched_skills": ["Python", "SQL"],
  "missing_skills": ["Machine Learning"],
  "report": "RESUME SCREENING REPORT\n...",
  "status": "Eligible for Interview",
  "created_at": "2024-01-15T10:30:00"
}
```

---

## Security Considerations

### 1. Password Security
- Passwords hashed with bcrypt (not stored in plain text)
- Salt automatically generated
- Resistant to rainbow table attacks

### 2. JWT Tokens
- Signed with SECRET_KEY
- Expiration time (30 minutes default)
- Verified on each protected request
- Stored in HTTP-only cookies (frontend)

### 3. File Upload Security
- Only PDF files allowed
- File size limit (10MB)
- Files stored outside web root
- Unique filenames with timestamps

### 4. Database Security
- SQL injection prevented by SQLAlchemy ORM
- Parameterized queries
- Role-based access control

### 5. CORS Protection
- Only allowed origins can access API
- Credentials required for cross-origin requests

---

## Performance Optimization

### 1. Embedding Caching
Future: Cache embeddings to avoid recalculation

### 2. Database Indexing
- Index on user_id for faster queries
- Index on email for login
- Index on resume_id and jd_id for screening results

### 3. Lazy Loading
- Load screening results only when needed
- Paginate large result sets

### 4. Model Optimization
- all-MiniLM-L6-v2 is already optimized
- Consider GPU acceleration for production

---

## Scaling Considerations

### Horizontal Scaling
- Stateless FastAPI backend (can run multiple instances)
- Load balancer (nginx, AWS ELB)
- Database connection pooling

### Vertical Scaling
- Increase server resources
- GPU for embedding generation
- Caching layer (Redis)

### Database Scaling
- Read replicas for queries
- Partitioning by user_id
- Archive old screening results

---

## Testing Strategy

### Unit Tests
- Test embedding generation
- Test similarity calculation
- Test skill extraction

### Integration Tests
- Test API endpoints
- Test database operations
- Test authentication flow

### End-to-End Tests
- Test complete screening pipeline
- Test user workflows

---

## Future Enhancements

### Phase 2: AI Interview Agent
- Conduct live video interviews
- Ask follow-up questions
- Evaluate responses

### Phase 3: Interview Feedback
- Analyze interview performance
- Generate feedback report
- Score interview responses

### Phase 4: Candidate Ranking
- Compare multiple candidates
- Rank by overall fit
- Generate comparison report

### Phase 5: Admin Dashboard
- Analytics and reporting
- User management
- System monitoring

---

## Learning Outcomes

By building this project, you'll learn:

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
   - Relational database modeling
   - PostgreSQL
   - SQL queries

5. **Full-Stack Integration**
   - End-to-end application flow
   - Authentication and authorization
   - File handling
   - Error handling

6. **Production Practices**
   - Environment configuration
   - Error handling
   - Logging
   - Security best practices

