from fastapi import FastAPI
from app.database import Base, engine

from app.routers import auth, students, teachers, staff

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(auth.router)
app.include_router(students.router)
app.include_router(teachers.router)
app.include_router(staff.router)
