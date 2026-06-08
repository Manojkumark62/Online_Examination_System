"""Service layer for exam management."""
from sqlalchemy.orm import Session
from models.exam_questions import ExamQuestion
from models.exams import Exam


def create_exam(db: Session, name: str, duration: int, passing_marks: int):
    """Create a new exam."""
    exam = Exam(name=name, duration=duration, passing_marks=passing_marks)
    db.add(exam)
    db.commit()
    db.refresh(exam)
    return exam


def assign_questions(db: Session, exam_id: int, question_ids: list[int]):
    """Assign questions to an exam."""
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise ValueError(f"Exam with ID {exam_id} not found")
    
    for qid in question_ids:
        # Check if already assigned
        existing = db.query(ExamQuestion).filter(
            ExamQuestion.exam_id == exam_id,
            ExamQuestion.question_id == qid
        ).first()
        if not existing:
            eq = ExamQuestion(exam_id=exam_id, question_id=qid)
            db.add(eq)
    
    db.commit()
    return {"exam_id": exam_id, "questions_assigned": question_ids}


def get_exam_by_id(db: Session, exam_id: int):
    """Get an exam by ID."""
    return db.query(Exam).filter(Exam.id == exam_id).first()


def get_all_exams(db: Session):
    """Get all exams."""
    return db.query(Exam).all()


def get_exam_questions(db: Session, exam_id: int):
    """Get all questions for an exam."""
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise ValueError(f"Exam with ID {exam_id} not found")
    return exam.exam_questions
