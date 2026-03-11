# GitHub Upload Guide - Complete Instructions

## 📋 Pre-Upload Checklist

Before uploading to GitHub, ensure:
- [ ] Git is installed on your system
- [ ] GitHub account created
- [ ] Project is ready for public/private repository
- [ ] Sensitive files are in .gitignore
- [ ] README.md is complete
- [ ] All dependencies are documented

---

## 🔐 Step 1: Update .gitignore

The `.gitignore` file tells Git which files NOT to upload. This is critical for security and keeping the repo clean.

### Current .gitignore Location
```
demo_2/.gitignore
```

### Update .gitignore with this content:

```
# Environment Variables (SENSITIVE - NEVER COMMIT)
.env
.env.local
.env.*.local
*.env

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
pip-wheel-metadata/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST
venv/
ENV/
env/
.venv

# Node/Frontend
node_modules/
.next/
out/
.nuxt/
dist/
.cache/
.vuepress/dist/
.serverless/
.fusebox/
.dynamodb/
.tern-port
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store
*.sublime-project
*.sublime-workspace

# Database
*.db
*.sqlite
*.sqlite3
postgres_data/

# Uploads (User-generated files)
uploads/
*.pdf
*.doc
*.docx

# Logs
logs/
*.log

# OS
.DS_Store
Thumbs.db

# Testing
.pytest_cache/
.coverage
htmlcov/

# Build
dist/
build/
*.egg-info/

# Temporary files
*.tmp
*.temp
.tmp/

# Secrets and credentials
secrets/
credentials/
*.pem
*.key
*.crt

# API Keys and tokens (if accidentally committed)
*_key.txt
*_token.txt
*_secret.txt
```

---

## 🔑 Step 2: Secure Sensitive Files

### Files to NEVER commit:
- ✅ `.env` - Contains GROQ_API_KEY, DATABASE_URL, etc.
- ✅ `.env.local` - Frontend environment variables
- ✅ `uploads/` - User-uploaded resumes
- ✅ `node_modules/` - Dependencies (reinstall with npm install)
- ✅ `venv/` - Python virtual environment

### Create .env.example (for documentation):

**File: `backend/.env.example`**
```
# Database Configuration
DATABASE_URL=postgresql://postgres:password@localhost:5432/interview_ai

# Groq LLM Configuration
GROQ_API_KEY=your_groq_api_key_here

# JWT Configuration
SECRET_KEY=your-secret-key-change-in-production

# File Upload Configuration
UPLOAD_DIR=./uploads
```

**File: `frontend/.env.local.example`**
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 📝 Step 3: Create/Update README.md

Your README.md already exists, but ensure it includes:
- ✅ Project description
- ✅ Features
- ✅ Tech stack
- ✅ Setup instructions
- ✅ How to run
- ✅ Environment variables needed
- ✅ Contributing guidelines
- ✅ License

---

## 🚀 Step 4: Initialize Git Repository

### 4.1 Open Terminal in Project Root
```bash
cd c:\Users\ASUS VivoBook\Desktop\demo_2
```

### 4.2 Initialize Git
```bash
git init
```

### 4.3 Add All Files
```bash
git add .
```

### 4.4 Check What Will Be Committed
```bash
git status
```

**Expected Output:**
- Should NOT show `.env`, `node_modules/`, `venv/`, `uploads/`
- Should show all source code files
- Should show documentation files

### 4.5 Create Initial Commit
```bash
git commit -m "Initial commit: GenAI Interview Assistant with Groq LLM integration"
```

---

## 🌐 Step 5: Create GitHub Repository

### 5.1 Go to GitHub
- Visit https://github.com/new
- Sign in to your account

### 5.2 Create New Repository
- **Repository name:** `genai-interview-assistant` (or your preferred name)
- **Description:** "AI-powered resume screening system using Groq LLM and semantic similarity"
- **Visibility:** Choose Public or Private
- **Initialize repository:** Leave unchecked (we already have git initialized)
- Click "Create repository"

### 5.3 Copy Repository URL
After creation, you'll see:
```
https://github.com/YOUR_USERNAME/genai-interview-assistant.git
```

---

## 🔗 Step 6: Connect Local Repository to GitHub

### 6.1 Add Remote Repository
```bash
git remote add origin https://github.com/YOUR_USERNAME/genai-interview-assistant.git
```

Replace `YOUR_USERNAME` with your actual GitHub username.

### 6.2 Verify Remote
```bash
git remote -v
```

**Expected Output:**
```
origin  https://github.com/YOUR_USERNAME/genai-interview-assistant.git (fetch)
origin  https://github.com/YOUR_USERNAME/genai-interview-assistant.git (push)
```

---

## 📤 Step 7: Push to GitHub

### 7.1 Rename Branch (if needed)
```bash
git branch -M main
```

### 7.2 Push to GitHub
```bash
git push -u origin main
```

**First time:** You may be prompted for authentication
- Use GitHub Personal Access Token (recommended)
- Or GitHub username/password

### 7.3 Verify Upload
- Go to https://github.com/YOUR_USERNAME/genai-interview-assistant
- Verify all files are there
- Verify `.env` and `node_modules/` are NOT there

---

## 🔄 Step 8: Ongoing Git Workflow

### Making Changes
```bash
# Make changes to files
# ...

# Check status
git status

# Stage changes
git add .

# Commit changes
git commit -m "Descriptive message about changes"

# Push to GitHub
git push
```

### Good Commit Messages
```
✅ Good:
- "Add Groq LLM integration for skill extraction"
- "Fix bcrypt compatibility issue"
- "Update documentation for deployment"

❌ Bad:
- "fix"
- "update"
- "changes"
```

---

## 📋 File Structure in GitHub

Your repository should look like:
```
genai-interview-assistant/
├── backend/
│   ├── agents/
│   │   └── resume_screening_agent.py
│   ├── routers/
│   │   ├── auth_routes.py
│   │   ├── job_routes.py
│   │   └── resume_routes.py
│   ├── .env.example                    ✅ (no .env)
│   ├── auth.py
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── requirements.txt
│   ├── schemas.py
│   └── test_groq_screening.py
├── frontend/
│   ├── components/
│   ├── pages/
│   ├── styles/
│   ├── utils/
│   ├── .env.local.example              ✅ (no .env.local)
│   ├── package.json
│   ├── next.config.js
│   ├── tailwind.config.js
│   └── postcss.config.js
├── .gitignore                          ✅ (updated)
├── README.md                           ✅ (complete)
├── GROQ_LLM_INTEGRATION.md
├── GROQ_QUICKSTART.md
├── DEPLOYMENT_CHECKLIST.md
├── APPLICATION_MANAGEMENT.md
└── [other documentation files]
```

---

## 🔐 Security Checklist

Before pushing, verify:
- [ ] `.env` is in `.gitignore`
- [ ] `.env.local` is in `.gitignore`
- [ ] `node_modules/` is in `.gitignore`
- [ ] `venv/` is in `.gitignore`
- [ ] `uploads/` is in `.gitignore`
- [ ] No API keys in any committed files
- [ ] No passwords in any committed files
- [ ] `.env.example` shows structure without secrets

---

## 🆘 Troubleshooting

### Issue: "fatal: not a git repository"
**Solution:**
```bash
git init
```

### Issue: "fatal: 'origin' does not appear to be a 'git' repository"
**Solution:**
```bash
git remote add origin https://github.com/YOUR_USERNAME/repo.git
```

### Issue: "Permission denied (publickey)"
**Solution:** Use HTTPS instead of SSH, or set up SSH keys:
```bash
# Use HTTPS
git remote set-url origin https://github.com/YOUR_USERNAME/repo.git
```

### Issue: ".env file was committed"
**Solution:**
```bash
# Remove from git history
git rm --cached .env
git commit -m "Remove .env file"
git push
```

### Issue: "node_modules was committed"
**Solution:**
```bash
# Remove from git history
git rm -r --cached node_modules/
git commit -m "Remove node_modules"
git push
```

---

## 📚 Additional GitHub Features

### Add GitHub Actions (CI/CD)
Create `.github/workflows/test.yml`:
```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
      - run: pip install -r backend/requirements.txt
      - run: cd backend && python test_groq_screening.py
```

### Add License
Create `LICENSE` file (MIT License recommended):
```
MIT License

Copyright (c) 2025 [Your Name]

Permission is hereby granted, free of charge...
```

### Add Contributing Guidelines
Create `CONTRIBUTING.md`:
```markdown
# Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request
```

---

## 🎯 Quick Reference Commands

```bash
# Initialize repository
git init

# Add all files
git add .

# Commit changes
git commit -m "message"

# Add remote
git remote add origin https://github.com/USERNAME/repo.git

# Push to GitHub
git push -u origin main

# Check status
git status

# View commit history
git log

# Create new branch
git checkout -b feature-name

# Switch branch
git checkout main

# Merge branch
git merge feature-name

# Pull latest changes
git pull
```

---

## 📊 Repository Settings (GitHub)

After uploading, configure:

1. **Settings → General**
   - Add description
   - Add topics (ai, resume, screening, groq, fastapi, nextjs)

2. **Settings → Branches**
   - Set main as default branch
   - Add branch protection rules

3. **Settings → Collaborators**
   - Add team members if needed

4. **Settings → Secrets**
   - Add GROQ_API_KEY for CI/CD (if using GitHub Actions)

---

## ✅ Final Checklist

- [ ] `.gitignore` updated with all sensitive files
- [ ] `.env.example` created with structure
- [ ] `.env.local.example` created with structure
- [ ] README.md is complete and accurate
- [ ] Git initialized locally
- [ ] GitHub repository created
- [ ] Remote added to local repository
- [ ] Initial commit pushed to GitHub
- [ ] Verified files on GitHub (no .env, node_modules, etc.)
- [ ] Repository is public/private as desired

---

## 🚀 You're Ready!

Your project is now on GitHub and ready for:
- ✅ Sharing with others
- ✅ Collaboration
- ✅ Version control
- ✅ Backup
- ✅ Portfolio showcase

---

**Last Updated:** 2025-03-10
**Version:** 1.0
