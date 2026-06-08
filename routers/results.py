"""Router for student results/grades."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.results import ResultResponse, ExamHistoryResponse
from services.results_service import view_result, exam_history, get_result_by_id
from database import get_db
from dependencies.roles import require_role
from typing import List

router = APIRouter(prefix="/results", tags=["Results"])


@router.get("/{result_id}", response_model=ResultResponse)
def get_result(result_id: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN", "STUDENT"]))):
    """Get a specific result."""
    result = get_result_by_id(db, result_id)
    if not result:
        raise HTTPException(status_code=404, detail="Result not found")
    return result


@router.get("/student/{student_id}/exam/{exam_id}", response_model=ResultResponse)
def view(student_id: int, exam_id: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN", "STUDENT"]))):
    """Get result for a student's exam."""
    result = view_result(db, student_id, exam_id)
    if not result:
        raise HTTPException(status_code=404, detail="Result not found")
    return result


@router.get("/student/{student_id}/history", response_model=List[ExamHistoryResponse])
def history(student_id: int, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN", "STUDENT"]))):
    """Get exam history for a student."""
    results = exam_history(db, student_id)
    if not results:
        raise HTTPException(status_code=404, detail="No exam results found")
    return results
