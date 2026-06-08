from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from routers import auth, roles, questions, exams, student, results, reports, subjects
from core.database_init import init_database, init_roles

# Create all tables
Base.metadata.create_all(bind=engine)

# Initialize database
init_database()
init_roles()

# Initialize FastAPI app
app = FastAPI(title="Online Examination System")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(auth.router)
app.include_router(roles.router)
app.include_router(subjects.router)
app.include_router(questions.router)
app.include_router(exams.router)
app.include_router(student.router)
app.include_router(results.router)
app.include_router(reports.router)

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to the Online Examination System API"}