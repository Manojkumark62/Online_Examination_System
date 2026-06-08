"""Router for question management endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.questions import QuestionCreate, QuestionUpdate, QuestionResponse
from services.questions_service import add_question, update_question, delete_question, list_questions_by_subject
from database import get_db
from dependencies.roles import require_role
from typing import List

router = APIRouter(prefix="/questions", tags=["Questions"])


@router.post("/create", response_model=QuestionResponse)
def create(request: QuestionCreate, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Create a new question (Admin only)."""
    try:
        return add_question(db, request.subject_id, request.text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.put("/update", response_model=QuestionResponse)
def update(request: QuestionUpdate, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Update a question (Admin only)."""
    try:
        return update_question(db, request.id, request.text)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.delete("/delete")
def delete(qid: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Delete a question (Admin only)."""
    try:
        return delete_question(db, qid)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.get("/subject/{subject_id}", response_model=List[QuestionResponse])
def list_by_subject(subject_id: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN", "STUDENT"]))):
    """Get all questions for a subject."""
    questions = list_questions_by_subject(db, subject_id)
    if not questions:
        raise HTTPException(status_code=404, detail="No questions found for this subject")
    return questions
