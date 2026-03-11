"""
Test script for Groq LLM-based resume screening
"""

from agents.resume_screening_agent import ResumeScreeningAgent

# Sample resume text
sample_resume = """
John Doe
john.doe@email.com | (555) 123-4567

PROFESSIONAL SUMMARY
Experienced Full-Stack Developer with 5 years of expertise in building scalable web applications.

TECHNICAL SKILLS
Languages: Python, JavaScript, TypeScript, SQL
Frontend: React, Vue.js, HTML, CSS, Tailwind CSS
Backend: FastAPI, Node.js, Express, Django
Databases: PostgreSQL, MongoDB, Redis
Cloud & DevOps: AWS, Docker, Kubernetes, CI/CD, GitHub Actions
Tools: Git, Jira, Postman, VS Code

EXPERIENCE
Senior Developer at Tech Corp (2022-Present)
- Built microservices using FastAPI and Docker
- Implemented CI/CD pipelines with GitHub Actions
- Managed PostgreSQL and MongoDB databases
- Deployed applications on AWS using Kubernetes

Full-Stack Developer at StartUp Inc (2020-2022)
- Developed React frontend with TypeScript
- Created REST APIs using Node.js and Express
- Implemented Redis caching for performance
- Worked with Docker for containerization

EDUCATION
Bachelor of Science in Computer Science
University of Technology, 2020
"""

# Sample job description
sample_jd = """
Senior Full-Stack Developer

We are looking for an experienced Full-Stack Developer to join our team.

Required Skills:
- Python
- React
- PostgreSQL
- Docker
- AWS
- FastAPI
- TypeScript
- Kubernetes

Nice to Have:
- Machine Learning
- GraphQL
- Microservices Architecture
"""

# Required skills from JD
required_skills = [
    "Python",
    "React",
    "PostgreSQL",
    "Docker",
    "AWS",
    "FastAPI",
    "TypeScript",
    "Kubernetes"
]

# Initialize agent
print("Initializing Groq LLM Resume Screening Agent...")
agent = ResumeScreeningAgent()

# Screen resume
print("\nScreening resume against job description...")
print("=" * 60)

results = agent.screen_resume(sample_resume, sample_jd, required_skills)

print(f"\nSimilarity Score: {results['similarity_score']:.1f}%")
print(f"Status: {results['status']}")
print(f"\nMatched Skills: {', '.join(results['matched_skills'])}")
print(f"Missing Skills: {', '.join(results['missing_skills'])}")
print("\nReport:")
print(results['report'])
