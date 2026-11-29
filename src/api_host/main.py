from fastapi import FastAPI
from api_host.modules.resume.router import router as resume_router

app = FastAPI(title="APIHost")

app.include_router(resume_router)