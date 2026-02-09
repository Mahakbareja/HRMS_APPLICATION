import sys
import os
from pathlib import Path

# Add the project root (parent of 'api') to the Python path
path_root = Path(__file__).parents[1]
sys.path.append(str(path_root))

from fastapi import FastAPI
from app.database import Base, engine 
from app.routers import employees, attendance
from fastapi.middleware.cors import CORSMiddleware

# Create tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Add CORS middleware to allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(employees.router)
app.include_router(attendance.router)

@app.get("/")
def root():
    return {"message": "HRMS Backend Running"}