# Code Walkthrough - GenAI Interview Assistant

## Overview

This document explains each component of the application step-by-step.

---

## BACKEND COMPONENTS

### 1. config.py - Configuration Management

**Purpose:** Centralize all configuration settings

**Key Points:**
- Load environment variables from `.env` file
- Define database URL, JWT settings, file upload limits
- Configure CORS allowed origins
- Set embedding model name

**Why it matters:**
- Easy to change settings without modifying code
- Different configs for dev/prod
- Secure (secrets in .env, not in code)

```python
# Example: Change database in one place
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://...")
```

---

### 2. models.py - Database Models

**Purpose:** Define database tables using SQLAlchemy ORM

**Tables:**
1. **User** - Stores user information
   - id, name, email, password_hash, role
   - Relationships: resumes, job_descriptions

2. **JobDescription** - Job postings
   - id, user_id, title, company, description, required_skills
   - Relationships: user, screening_results

3. **Resume** - Uploaded resumes
   - id, user_id, file_path, extracted_text
   - Relationships: user, screening_results

4. **ScreeningResult** - AI screening results
   - id, resume_id, jd_id, similarity_score, matched_skills, missing_skills, report, status
   - Relationships: resume, job_description

**Why it matters:**
- ORM automatically creates SQL tables
- Type safety and validation
- Relationships make queries easier

```python
# Example: Create a user
user = User(name="John", email="john@example.com", password_hash="...", role="interviewee")
db.add(user)
db.commit()
```

---

### 3. database.py - Database Connection

**Purpose:** Manage database connection and session

**Key Functions:**
- `create_engine()` - Create database connection
- `SessionLocal()` - Create session factory
- `get_db()` - FastAPI dependency for getting session
- `init_db()` - Create all tables

**Why it matters:**
- Centralized connection management
- Dependency injection for FastAPI
- Automatic session cleanup

```python
# Example: Use in FastAPI route
@app.get("/items")
def get_items(db: Session = Depends(get_db)):
    return db.query(Item).all()
```

---

### 4. schemas.py - Request/Response Validation

**Purpose:** Define Pydantic models for API validation

**Key Schemas:**
- `UserRegister` - Registration request
- `UserLogin` - Login request
- `TokenResponse` - JWT token response
- `JobDescriptionCreate` - Create job request
- `ScreeningResultResponse` - Screening result response

**Why it matters:**
- Automatic request validation
- Type hints for IDE autocomplete
- Automatic API documentation
- Serialization/deserialization

```python
# Example: Automatic validation
@app.post("/register")
def register(user: UserRegister):  # Automatically validated
    # user.name, user.email, user.password, user.role
    pass
```

---

### 5. auth.py - Authentication & Authorization

**Purpose:** Handle password hashing and JWT tokens

**Key Functions:**
- `hash_password()` - Hash password with bcrypt
- `verify_password()` - Verify password against hash
- `create_access_token()` - Generate JWT token
- `verify_token()` - Verify JWT token
- `get_current_user()` - FastAPI dependency for protected routes

**Why it matters:**
- Secure password storage (bcrypt)
- Stateless authentication (JWT)
- Easy route protection

```python
# Example: Protect a route
@app.get("/protected")
def protected_route(user_id: int = Depends(get_current_user)):
    # Only authenticated users can access
    pass
```

---

### 6. agents/resume_screening_agent.py - AI Screening Logic

**Purpose:** Core AI pipeline for resume screening

**Key Methods:**

1. **extract_text_from_pdf()**
   - Read PDF file
   - Extract text from all pages
   - Return concatenated text

2. **clean_text()**
   - Convert to lowercase
   - Remove extra whitespace
   - Remove special characters

3. **extract_skills()**
   - Match text against skill dictionary
   - Return found skills

4. **generate_embeddings()**
   - Convert text to vector (384 dimensions)
   - Uses sentence-transformers model

5. **calculate_similarity()**
   - Compute cosine similarity between vectors
   - Convert to percentage (0-100%)

6. **compare_skills()**
   - Find matched skills
   - Find missing skills

7. **generate_report()**
   - Create formatted report
   - Include score, skills, recommendation

8. **screen_resume()**
   - Main pipeline: extract → clean → embed → compare → report

**Why it matters:**
- Modular design (each step is separate)
- Easy to test and debug
- Easy to modify/improve

```python
# Example: Use the agent
agent = ResumeScreeningAgent()
result = agent.screen_resume(
    resume_text="I have Python and SQL experience",
    jd_text="Looking for Python developer",
    jd_required_skills=["Python", "SQL"]
)
# Returns: {similarity_score, matched_skills, missing_skills, report, status}
```

---

### 7. routers/auth_routes.py - Authentication Endpoints

**Endpoints:**
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get token

**Flow:**
1. Register: Validate email → Hash password → Store in DB
2. Login: Find user → Verify password → Create JWT token

**Why it matters:**
- Handles user authentication
- Secure password handling
- JWT token generation

---

### 8. routers/job_routes.py - Job Description Endpoints

**Endpoints:**
- `POST /jobs/create` - Create job (recruiter only)
- `GET /jobs/` - Get user's jobs
- `GET /jobs/{job_id}` - Get specific job

**Why it matters:**
- Recruiters can create job postings
- Role-based access control
- Store job requirements

---

### 9. routers/resume_routes.py - Resume & Screening Endpoints

**Endpoints:**
- `POST /resumes/upload` - Upload resume PDF
- `POST /resumes/screen` - Screen resume against JD
- `GET /resumes/my-resumes` - Get user's resumes
- `GET /resumes/screening-results/{resume_id}` - Get results

**Key Logic:**
1. Upload: Validate file → Save to disk → Extract text → Store in DB
2. Screen: Get resume & JD → Run AI agent → Store results

**Why it matters:**
- Handles file uploads
- Runs AI screening
- Stores results

---

### 10. main.py - FastAPI Application

**Purpose:** Create and configure FastAPI app

**Key Setup:**
- Create FastAPI instance
- Add CORS middleware
- Mount upload directory
- Include routers
- Initialize database

**Why it matters:**
- Entry point for backend
- Combines all components
- Configures middleware

---

## FRONTEND COMPONENTS

### 1. utils/api.js - API Client

**Purpose:** Handle all API communication

**Key Functions:**
- `authAPI.register()` - Register user
- `authAPI.login()` - Login user
- `jobAPI.createJob()` - Create job
- `jobAPI.getJobs()` - Get jobs
- `resumeAPI.uploadResume()` - Upload resume
- `resumeAPI.screenResume()` - Screen resume

**Why it matters:**
- Centralized API calls
- Automatic token injection
- Error handling
- Automatic redirect on 401

```javascript
// Example: Use API
const response = await authAPI.login({
  email: "user@example.com",
  password: "password123"
});
```

---

### 2. utils/auth.js - Authentication Utilities

**Purpose:** Manage authentication state

**Key Functions:**
- `setAuthToken()` - Store token and user info
- `getAuthToken()` - Get stored token
- `clearAuth()` - Clear authentication
- `isAuthenticated()` - Check if logged in
- `isInterviewer()` - Check if recruiter
- `isInterviewee()` - Check if candidate

**Why it matters:**
- Centralized auth state
- Easy to check authentication
- Easy to clear on logout

---

### 3. components/Navbar.js - Navigation Bar

**Purpose:** Display navigation and user menu

**Features:**
- Logo and branding
- Navigation links
- Login/Logout buttons
- Role-based navigation

**Why it matters:**
- Consistent navigation
- Easy access to dashboards
- Logout functionality

---

### 4. components/ProtectedRoute.js - Route Protection

**Purpose:** Protect routes that require authentication

**Features:**
- Check if user is authenticated
- Check if user has required role
- Redirect to login if not authenticated
- Redirect to home if wrong role

**Why it matters:**
- Prevent unauthorized access
- Role-based access control
- Automatic redirects

```javascript
// Example: Use protected route
<ProtectedRoute requiredRole="interviewer">
  <InterviewerDashboard />
</ProtectedRoute>
```

---

### 5. pages/index.js - Landing Page

**Purpose:** Welcome page with role selection

**Features:**
- Project description
- Role cards (Recruiter/Candidate)
- How it works section
- Call-to-action buttons

**Why it matters:**
- First impression
- Clear role selection
- Explains features

---

### 6. pages/register.js - Registration Page

**Purpose:** User registration

**Features:**
- Name, email, password fields
- Role selection dropdown
- Form validation
- Error messages
- Link to login

**Why it matters:**
- User onboarding
- Role selection
- Error handling

---

### 7. pages/login.js - Login Page

**Purpose:** User authentication

**Features:**
- Email and password fields
- Form validation
- Error messages
- Link to registration
- Redirect based on role

**Why it matters:**
- User authentication
- Role-based redirect
- Error handling

---

### 8. pages/interviewer/dashboard.js - Recruiter Dashboard

**Purpose:** Recruiter interface

**Features:**
- Create job description form
- List of created jobs
- Job details display
- Skills display

**Why it matters:**
- Recruiters can create jobs
- View all job postings
- Manage job descriptions

---

### 9. pages/interviewee/dashboard.js - Candidate Dashboard

**Purpose:** Candidate interface

**Features:**
- Resume upload form
- List of uploaded resumes
- Job description selector
- Screen resume button
- Screening results display
- Skill matching display
- Status display (Eligible/Rejected)

**Why it matters:**
- Candidates can upload resumes
- Screen against jobs
- View results
- See eligibility status

---

### 10. pages/_app.js - App Wrapper

**Purpose:** Global app configuration

**Features:**
- Import global styles
- Include Navbar on all pages
- Wrap all pages with layout

**Why it matters:**
- Consistent layout
- Global styles
- Navigation on all pages

---

### 11. styles/globals.css - Global Styles

**Purpose:** Global CSS and TailwindCSS setup

**Features:**
- TailwindCSS directives
- Reset styles
- Custom utilities

**Why it matters:**
- Consistent styling
- TailwindCSS integration
- Custom utilities

---

## DATA FLOW EXAMPLES

### Registration Flow

```
User fills form
    ↓
POST /auth/register
    ↓
Backend validates email unique
    ↓
Backend hashes password
    ↓
Backend stores in database
    ↓
Frontend redirects to login
```

### Login Flow

```
User enters credentials
    ↓
POST /auth/login
    ↓
Backend finds user by email
    ↓
Backend verifies password
    ↓
Backend creates JWT token
    ↓
Frontend stores token in cookie
    ↓
Frontend redirects to dashboard
```

### Resume Screening Flow

```
Candidate uploads resume
    ↓
POST /resumes/upload
    ↓
Backend validates PDF
    ↓
Backend saves file
    ↓
Backend extracts text
    ↓
Backend stores in database
    ↓
Frontend shows success
    ↓
Candidate selects job
    ↓
POST /resumes/screen
    ↓
Backend gets resume & JD
    ↓
Backend runs AI agent:
    - Extract text
    - Clean text
    - Generate embeddings
    - Calculate similarity
    - Extract skills
    - Generate report
    ↓
Backend stores results
    ↓
Frontend displays results:
    - Similarity score
    - Matched skills
    - Missing skills
    - Status (Eligible/Rejected)
```

---

## KEY CONCEPTS

### Embeddings
- Text → Vector (384 numbers)
- Similar texts have similar vectors
- Used for semantic comparison

### Cosine Similarity
- Measure angle between vectors
- 0 = different, 1 = identical
- Converted to percentage

### JWT Tokens
- Signed token with user info
- Sent with each request
- Verified on backend

### Role-Based Access
- Users have role: "interviewer" or "interviewee"
- Routes check role before allowing access
- Different dashboards for each role

### Skill Matching
- Extract skills from resume
- Compare with required skills
- Show matched and missing

---

## TESTING CHECKLIST

- [ ] Register as recruiter
- [ ] Create job description
- [ ] Register as candidate
- [ ] Upload resume
- [ ] Screen resume
- [ ] Check similarity score
- [ ] Check matched skills
- [ ] Check missing skills
- [ ] Check status (Eligible/Rejected)
- [ ] Logout and login again
- [ ] View previous screening results

---

## COMMON MODIFICATIONS

### Add New Skill
Edit `backend/agents/resume_screening_agent.py`:
```python
self.common_skills = {
    # ... existing skills ...
    "new_skill",  # Add here
}
```

### Change Eligibility Threshold
Edit `backend/agents/resume_screening_agent.py`:
```python
status = "Eligible for Interview" if similarity_score >= 75 else "Rejected"  # Change 80 to 75
```

### Add New Job Field
1. Add field to `JobDescription` model in `models.py`
2. Add field to `JobDescriptionCreate` schema in `schemas.py`
3. Update form in `frontend/pages/interviewer/dashboard.js`

### Change Embedding Model
Edit `backend/config.py`:
```python
EMBEDDING_MODEL = "all-mpnet-base-v2"  # Change model name
```

---

## DEBUGGING TIPS

### Check API Response
Open browser DevTools → Network tab → See request/response

### Check Database
```bash
psql -U postgres -d interview_ai
SELECT * FROM users;
SELECT * FROM screening_results;
```

### Check Logs
- Backend: Console output when running `python main.py`
- Frontend: Browser console (F12)

### Test API Directly
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123"}'
```

