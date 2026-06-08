"""Router for reports and statistics endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from schemas.reports import TopScorer, SubjectPerformance, ExamStatistics
from services.reports_service import top_scorers, subject_performance, exam_statistics
from database import get_db
from dependencies.roles import require_role
from typing import List

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/top-scorers", response_model=List[TopScorer])
def get_top_scorers(limit: int = 10, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Get top performing students."""
    return top_scorers(db, limit)


@router.get("/subject/{subject_id}", response_model=SubjectPerformance)
def get_subject_performance(subject_id: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Get performance statistics for a subject."""
    return subject_performance(db, subject_id)


@router.get("/exam/{exam_id}", response_model=ExamStatistics)
def get_exam_statistics(exam_id: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Get statistics for a specific exam."""
    return exam_statistics(db, exam_id)
