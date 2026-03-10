from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from models import *
from schemas import *

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-powered CRM API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "AI-powered CRM API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
