from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from models import Base
from database import init_db, engine
from config import ALLOWED_ORIGINS, UPLOAD_DIR
from routers import auth_routes, job_routes, resume_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GenAI Interview Assistant",
    description="AI-powered resume screening system",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

app.include_router(auth_routes.router)
app.include_router(job_routes.router)
app.include_router(resume_routes.router)


@app.get("/")
def read_root():
    return {
        "message": "GenAI Interview Assistant API",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
