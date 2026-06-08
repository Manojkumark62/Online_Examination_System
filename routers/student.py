"""Router for student exam operations."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.students import ExamStartRequest, ExamSubmitRequest, ExamSubmitResponse, StudentExamResponse
from services.student_service import start_exam, submit_exam, get_exam_questions
from database import get_db
from dependencies.roles import require_role
from utils.auth import get_current_user

router = APIRouter(prefix="/student", tags=["Student"])


@router.post("/exams/start", response_model=StudentExamResponse)
def start(request: ExamStartRequest, db: Session = Depends(get_db), user: dict = Depends(require_role(["STUDENT"]))):
    """Start an exam."""
    try:
        # Extract student_id from JWT token (email is stored as 'sub')
        student_email = user.get("sub")
        # Get student user ID from email
        from models.users import User
        student_user = db.query(User).filter(User.email == student_email).first()
        if not student_user:
            raise HTTPException(status_code=404, detail="Student not found")
        
        return start_exam(db, student_user.id, request.exam_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/exams/submit", response_model=ExamSubmitResponse)
def submit(request: ExamSubmitRequest, db: Session = Depends(get_db), user: dict = Depends(require_role(["STUDENT"]))):
    """Submit exam with score."""
    try:
        # Extract student_id from JWT token
        student_email = user.get("sub")
        from models.users import User
        student_user = db.query(User).filter(User.email == student_email).first()
        if not student_user:
            raise HTTPException(status_code=404, detail="Student not found")
        
        return submit_exam(db, student_user.id, request.exam_id, request.score)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/exams/{exam_id}/questions")
def get_questions(exam_id: int, db: Session = Depends(get_db), user: dict = Depends(require_role(["STUDENT"]))):
    """Get questions for an exam."""
    try:
        return get_exam_questions(db, exam_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
