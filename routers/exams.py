"""Router for exam management endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.exams import ExamCreate, ExamAssign, ExamResponse
from services.exams_service import create_exam, assign_questions, get_exam_by_id, get_all_exams
from database import get_db
from dependencies.roles import require_role
from typing import List

router = APIRouter(prefix="/exams", tags=["Exams"])


@router.post("/create", response_model=ExamResponse)
def create(request: ExamCreate, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Create a new exam (Admin only)."""
    try:
        return create_exam(db, request.name, request.duration, request.passing_marks)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post("/assign-questions")
def assign(request: ExamAssign, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Assign questions to an exam (Admin only)."""
    try:
        return assign_questions(db, request.exam_id, request.question_ids)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.get("/list", response_model=List[ExamResponse])
def list_exams(db: Session = Depends(get_db), user=Depends(require_role(["ADMIN", "STUDENT"]))):
    """Get all exams."""
    return get_all_exams(db)


@router.get("/{exam_id}", response_model=ExamResponse)
def get(exam_id: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN", "STUDENT"]))):
    """Get an exam by ID."""
    exam = get_exam_by_id(db, exam_id)
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")
    return exam
