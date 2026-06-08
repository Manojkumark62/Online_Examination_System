"""Service layer for reports and statistics."""
from sqlalchemy.orm import Session
from sqlalchemy import func
from models.results import Result
from models.exams import Exam
from models.exam_questions import ExamQuestion


def top_scorers(db: Session, limit: int = 10):
    """Get top performing students by score."""
    return db.query(Result).order_by(Result.score.desc()).limit(limit).all()


def subject_performance(db: Session, subject_id: int):
    """Get average performance for a subject across all exams."""
    results = db.query(Result).join(
        Exam, Result.exam_id == Exam.id
    ).join(
        ExamQuestion, ExamQuestion.exam_id == Exam.id
    ).all()
    
    if not results:
        return {"subject_id": subject_id, "avg_score": 0, "total_attempts": 0}
    
    scores = [r.score for r in results]
    avg_score = sum(scores) / len(scores) if scores else 0
    
    return {
        "subject_id": subject_id,
        "avg_score": round(avg_score, 2),
        "total_attempts": len(scores)
    }


def exam_statistics(db: Session, exam_id: int):
    """Get statistics for a specific exam."""
    results = db.query(Result).filter(Result.exam_id == exam_id).all()
    
    if not results:
        return {
            "exam_id": exam_id,
            "avg_score": 0,
            "total_attempts": 0,
            "passing_count": 0,
            "failing_count": 0
        }
    
    scores = [r.score for r in results]
    passing = [r for r in results if r.status == "PASS"]
    failing = [r for r in results if r.status == "FAIL"]
    
    avg_score = sum(scores) / len(scores) if scores else 0
    
    return {
        "exam_id": exam_id,
        "avg_score": round(avg_score, 2),
        "total_attempts": len(results),
        "passing_count": len(passing),
        "failing_count": len(failing)
    }
