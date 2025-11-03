from fastapi import FastAPI
from database import Base, engine
from routers import users, courses, grades

Base.metadata.create_all(bind=engine)

app = FastAPI(title="CRM FastAPI Project")

app.include_router(users.router)
app.include_router(courses.router)
app.include_router(grades.router)
