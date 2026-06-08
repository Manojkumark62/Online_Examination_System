"""Service layer for results/grades."""
from sqlalchemy.orm import Session
from models.results import Result


def view_result(db: Session, student_id: int, exam_id: int):
    """Get result for a student exam."""
    return db.query(Result).filter(
        Result.student_id == student_id,
        Result.exam_id == exam_id
    ).first()


def exam_history(db: Session, student_id: int):
    """Get all exam results for a student."""
    return db.query(Result).filter(Result.student_id == student_id).all()


def get_result_by_id(db: Session, result_id: int):
    """Get a specific result by ID."""
    return db.query(Result).filter(Result.id == result_id).first()
