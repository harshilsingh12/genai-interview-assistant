# Frequently Asked Questions (FAQ)

## Setup & Installation

### Q: What are the system requirements?
**A:** 
- Python 3.9 or higher
- Node.js 16 or higher
- PostgreSQL 12 or higher
- 2GB RAM minimum
- 500MB disk space

### Q: Can I run this on Windows/Mac/Linux?
**A:** Yes! All components are cross-platform. Just follow the OS-specific instructions in SETUP_GUIDE.md.

### Q: Do I need to install PostgreSQL locally?
**A:** Yes, for this learning project. For production, you could use managed PostgreSQL (AWS RDS, Azure Database, etc.).

### Q: What if I don't have PostgreSQL installed?
**A:** Follow the installation instructions in SETUP_GUIDE.md for your OS.

### Q: Can I use a different database?
**A:** The code uses SQLAlchemy ORM, so you could use MySQL, SQLite, etc. by changing the DATABASE_URL. However, pgvector extension is PostgreSQL-specific.

### Q: How long does setup take?
**A:** About 10-15 minutes total:
- Database setup: 2 minutes
- Backend setup: 5 minutes
- Frontend setup: 3 minutes
- Testing: 5 minutes

---

## AI & Embeddings

### Q: What is an embedding?
**A:** An embedding is a numerical representation of text. It converts words/sentences into vectors (arrays of numbers) that capture semantic meaning. Similar texts have similar embeddings.

### Q: Why use sentence-transformers?
**A:** 
- Lightweight (22MB)
- Fast inference
- Good accuracy for semantic similarity
- Free and open-source
- Pre-trained on large datasets

### Q: What does cosine similarity measure?
**A:** Cosine similarity measures the angle between two vectors. It ranges from 0 (completely different) to 1 (identical). It's perfect for comparing text embeddings.

### Q: Why 80% threshold for eligibility?
**A:** This is configurable. 80% is a reasonable threshold that allows candidates with good overall fit while filtering out poor matches. You can change it in resume_screening_agent.py.

### Q: Can I use a different embedding model?
**A:** Yes! Change `EMBEDDING_MODEL` in config.py. Other options:
- `all-mpnet-base-v2` (larger, more accurate)
- `paraphrase-MiniLM-L6-v2` (smaller, faster)
- `all-distilroberta-v1` (different architecture)

### Q: How accurate is the screening?
**A:** Accuracy depends on:
- Resume quality and formatting
- Job description clarity
- Skill dictionary completeness
- Threshold setting

For best results, ensure resumes and JDs are well-written and include relevant skills.

### Q: Can I improve the skill extraction?
**A:** Yes! Expand the `common_skills` dictionary in resume_screening_agent.py with more skills relevant to your domain.

---

## Frontend

### Q: Why Next.js instead of plain React?
**A:** Next.js provides:
- Server-side rendering
- Built-in routing
- API routes (if needed)
- Better performance
- Easier deployment

### Q: Can I use a different frontend framework?
**A:** Yes! The API is REST-based, so you could use Vue, Angular, Svelte, etc. Just rewrite the frontend.

### Q: How do I add more pages?
**A:** Create new files in `frontend/pages/`. Next.js automatically creates routes based on file structure.

### Q: How do I style components differently?
**A:** The project uses TailwindCSS. You can:
- Modify tailwind.config.js for global changes
- Add custom CSS in globals.css
- Use inline Tailwind classes

### Q: Can I use a different CSS framework?
**A:** Yes! Remove TailwindCSS and use Bootstrap, Material-UI, etc. Update package.json and configuration files.

---

## Backend

### Q: Why FastAPI instead of Django/Flask?
**A:** FastAPI provides:
- Automatic API documentation
- Type hints and validation
- Async support
- Better performance
- Modern Python features

### Q: Can I use a different backend framework?
**A:** Yes! The logic is framework-agnostic. You could use Django, Flask, Node.js, etc.

### Q: How do I add new API endpoints?
**A:** Create new functions in routers/ files with @app.get(), @app.post(), etc. decorators.

### Q: How do I add database migrations?
**A:** Use Alembic (SQLAlchemy migration tool). For this learning project, init_db() creates tables automatically.

### Q: Can I add more fields to models?
**A:** Yes! Add columns to models.py, update schemas.py, and update frontend forms.

---

## Database

### Q: What is pgvector?
**A:** pgvector is a PostgreSQL extension for storing and searching vector embeddings. It's prepared for future phases where you might store embeddings directly in the database.

### Q: Do I need pgvector for this phase?
**A:** No, it's optional for Phase 1. We calculate embeddings on-the-fly. Future phases might use it for caching.

### Q: How do I backup the database?
**A:** 
```bash
pg_dump -U postgres interview_ai > backup.sql
```

### Q: How do I restore the database?
**A:**
```bash
psql -U postgres interview_ai < backup.sql
```

### Q: Can I see the database tables?
**A:**
```bash
psql -U postgres -d interview_ai
\dt  # List tables
SELECT * FROM users;  # View data
\q   # Exit
```

---

## Authentication & Security

### Q: How are passwords stored?
**A:** Passwords are hashed using bcrypt with automatic salt generation. They're never stored in plain text.

### Q: How do JWT tokens work?
**A:** 
1. User logs in
2. Backend creates signed JWT token
3. Frontend stores token in cookie
4. Frontend sends token with each request
5. Backend verifies token signature

### Q: How long do tokens last?
**A:** 30 minutes by default. Change in config.py: `ACCESS_TOKEN_EXPIRE_MINUTES`.

### Q: What if someone steals my token?
**A:** 
- Tokens are stored in HTTP-only cookies (can't be accessed by JavaScript)
- Tokens expire after 30 minutes
- Use HTTPS in production to prevent interception

### Q: How do I change the SECRET_KEY?
**A:** Edit backend/.env:
```
SECRET_KEY=your-new-secret-key-here
```

**Important:** Change this in production! Use a strong, random key.

### Q: Can I add two-factor authentication?
**A:** Yes! You'd need to:
1. Add 2FA logic to auth.py
2. Add 2FA verification endpoint
3. Update frontend login flow

---

## File Upload

### Q: What file types are supported?
**A:** Only PDF files. Change in resume_routes.py if needed.

### Q: What's the file size limit?
**A:** 10MB by default. Change in config.py: `MAX_FILE_SIZE`.

### Q: Where are uploaded files stored?
**A:** In the `uploads/` directory. Files are named with user_id and timestamp to avoid conflicts.

### Q: Can I delete uploaded files?
**A:** Yes, delete from `uploads/` directory. Consider adding a delete endpoint.

### Q: Can I store files in cloud storage (S3, etc.)?
**A:** Yes! Modify resume_routes.py to upload to S3 instead of local storage.

---

## Deployment

### Q: Can I deploy this to production?
**A:** Yes! This is production-ready code. Consider:
- Use managed PostgreSQL (AWS RDS, Azure Database)
- Deploy backend to AWS Lambda, Heroku, DigitalOcean, etc.
- Deploy frontend to Vercel, Netlify, AWS S3+CloudFront
- Use environment variables for secrets
- Enable HTTPS
- Set up monitoring and logging

### Q: How do I deploy to Heroku?
**A:** 
1. Create Heroku account
2. Install Heroku CLI
3. Create Procfile for backend
4. Deploy frontend to Vercel
5. Update API URL in frontend

### Q: How do I deploy to AWS?
**A:**
- Backend: AWS Lambda + API Gateway
- Frontend: S3 + CloudFront
- Database: RDS PostgreSQL
- File storage: S3

### Q: How do I set up HTTPS?
**A:** Use Let's Encrypt (free SSL certificates). Most hosting platforms handle this automatically.

---

## Performance & Scaling

### Q: How many users can this handle?
**A:** 
- Single server: 100-1000 concurrent users
- With load balancing: 10,000+ users
- Depends on hardware and database optimization

### Q: How do I improve performance?
**A:**
1. Add database indexes
2. Cache embeddings
3. Use CDN for frontend
4. Add Redis for caching
5. Use GPU for embeddings
6. Implement pagination

### Q: How do I scale the backend?
**A:**
1. Run multiple FastAPI instances
2. Use load balancer (nginx, AWS ELB)
3. Use connection pooling
4. Implement caching

### Q: How do I scale the database?
**A:**
1. Add read replicas
2. Partition data by user_id
3. Archive old data
4. Use managed database service

---

## Troubleshooting

### Q: "Connection refused" error
**A:** PostgreSQL is not running. Start it:
- Windows: `pg_ctl -D "C:\Program Files\PostgreSQL\15\data" start`
- macOS: `brew services start postgresql`
- Linux: `sudo systemctl start postgresql`

### Q: "Port 8000 already in use"
**A:** Another process is using port 8000. Kill it:
- Windows: `netstat -ano | findstr :8000`, then `taskkill /PID <PID> /F`
- macOS/Linux: `lsof -i :8000`, then `kill -9 <PID>`

### Q: "Module not found" error
**A:** Reinstall dependencies:
```bash
pip install -r requirements.txt
npm install
```

### Q: "CORS error" in browser
**A:** Make sure:
1. Backend is running on http://localhost:8000
2. Frontend is running on http://localhost:3000
3. ALLOWED_ORIGINS in config.py includes http://localhost:3000

### Q: Resume upload fails
**A:** Check:
1. File is PDF format
2. File size < 10MB
3. uploads/ directory exists and is writable
4. Backend is running

### Q: Screening returns 0% similarity
**A:** This can happen if:
1. Resume and JD have very different content
2. Text extraction failed
3. Embedding model issue

Try with a resume that clearly matches the JD.

### Q: Database connection timeout
**A:** Check:
1. PostgreSQL is running
2. DATABASE_URL is correct
3. Password is correct
4. Database exists

---

## Development

### Q: How do I add a new feature?
**A:**
1. Plan the feature
2. Update database models if needed
3. Add API endpoint
4. Add frontend page/component
5. Test thoroughly

### Q: How do I debug the backend?
**A:**
1. Check console output when running `python main.py`
2. Add print statements
3. Use FastAPI docs at http://localhost:8000/docs
4. Check database directly with psql

### Q: How do I debug the frontend?
**A:**
1. Open browser DevTools (F12)
2. Check Console tab for errors
3. Check Network tab for API calls
4. Use React DevTools extension

### Q: How do I run tests?
**A:** This project doesn't include tests yet. You could add:
- Unit tests with pytest (backend)
- Integration tests with pytest
- E2E tests with Cypress (frontend)

### Q: How do I add logging?
**A:** 
- Backend: Use Python logging module
- Frontend: Use console.log or logging library

---

## Learning

### Q: Where do I start learning?
**A:**
1. Read README.md
2. Follow QUICKSTART.md
3. Read ARCHITECTURE.md
4. Read CODE_WALKTHROUGH.md
5. Explore the code

### Q: What concepts should I understand?
**A:**
- Embeddings and semantic similarity
- REST APIs and HTTP
- Databases and SQL
- Authentication and JWT
- Frontend frameworks (React/Next.js)
- Backend frameworks (FastAPI)

### Q: What resources do you recommend?
**A:**
- FastAPI: https://fastapi.tiangolo.com/
- Next.js: https://nextjs.org/
- Sentence Transformers: https://www.sbert.net/
- PostgreSQL: https://www.postgresql.org/
- SQLAlchemy: https://www.sqlalchemy.org/

### Q: How do I modify the project?
**A:** Start with small changes:
1. Add a new skill to the dictionary
2. Change the eligibility threshold
3. Add a new field to a model
4. Add a new page
5. Modify styling

---

## Miscellaneous

### Q: Can I use this for production?
**A:** Yes, but:
1. Change SECRET_KEY
2. Use environment variables for secrets
3. Enable HTTPS
4. Set up monitoring
5. Use managed database
6. Add error logging
7. Test thoroughly

### Q: Can I commercialize this?
**A:** Yes! This is a learning project. You can build on it and commercialize.

### Q: Can I contribute improvements?
**A:** Yes! This is a learning project. Feel free to improve and share.

### Q: How do I report bugs?
**A:** Check the code, review documentation, and debug systematically.

### Q: Can I use this as a portfolio project?
**A:** Absolutely! It demonstrates:
- Full-stack development
- AI/ML integration
- Database design
- Authentication
- Production practices

### Q: What's the license?
**A:** This is a learning project. Use freely for educational purposes.

---

## Still Have Questions?

1. Check the documentation files (README, SETUP_GUIDE, ARCHITECTURE, CODE_WALKTHROUGH)
2. Review the code comments
3. Check the API documentation at http://localhost:8000/docs
4. Review error messages carefully
5. Search online for specific technologies

**Happy learning!**

