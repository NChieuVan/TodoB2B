from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import tasks, webhooks
from app.core.config import settings
from app.core.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Borad API", 
    version="1.0.0",
    description="API for managing tasks within organizations."
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.FRONTEND_URL,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks.router)
app.include_router(webhooks.router)