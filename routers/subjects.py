"""Router for subject management endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.subjects import SubjectCreate, SubjectResponse
from services.subjects_service import create_subject, get_all_subjects, get_subject_by_id, update_subject, delete_subject
from database import get_db
from dependencies.roles import require_role
from typing import List

router = APIRouter(prefix="/subjects", tags=["Subjects"])


@router.post("/create", response_model=SubjectResponse)
def create(request: SubjectCreate, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Create a new subject (Admin only)."""
    try:
        return create_subject(db, request.name)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/list", response_model=List[SubjectResponse])
def list_subjects(db: Session = Depends(get_db), user=Depends(require_role(["ADMIN", "STUDENT", "INSTRUCTOR"]))):
    """Get all subjects."""
    return get_all_subjects(db)


@router.get("/{subject_id}", response_model=SubjectResponse)
def get(subject_id: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN", "STUDENT", "INSTRUCTOR"]))):
    """Get a subject by ID."""
    subject = get_subject_by_id(db, subject_id)
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found")
    return subject


@router.put("/{subject_id}", response_model=SubjectResponse)
def update(subject_id: int, request: SubjectCreate, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Update a subject (Admin only)."""
    try:
        return update_subject(db, subject_id, request.name)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.delete("/{subject_id}")
def delete(subject_id: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Delete a subject (Admin only)."""
    try:
        return delete_subject(db, subject_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
