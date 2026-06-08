"""Service layer for student exam operations."""
from sqlalchemy.orm import Session
from models.results import Result
from models.student import StudentExam
from models.exams import Exam


def start_exam(db: Session, student_id: int, exam_id: int):
    """Start an exam for a student."""
    # Check if exam exists
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise ValueError(f"Exam with ID {exam_id} not found")
    
    # Check if already started
    existing = db.query(StudentExam).filter(
        StudentExam.student_id == student_id,
        StudentExam.exam_id == exam_id,
        StudentExam.status == "started"
    ).first()
    if existing:
        raise ValueError("Exam already started for this student")
    
    se = StudentExam(student_id=student_id, exam_id=exam_id, status="started")
    db.add(se)
    db.commit()
    db.refresh(se)
    return se


def submit_exam(db: Session, student_id: int, exam_id: int, score: int):
    """Submit exam with score and mark as completed."""
    # Check if student_exam exists
    student_exam = db.query(StudentExam).filter(
        StudentExam.student_id == student_id,
        StudentExam.exam_id == exam_id
    ).first()
    if not student_exam:
        raise ValueError("Exam not started for this student")
    
    # Get exam to check passing marks
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise ValueError("Exam not found")
    
    # Determine pass/fail status
    status = "PASS" if score >= exam.passing_marks else "FAIL"
    
    # Create result
    result = Result(student_id=student_id, exam_id=exam_id, score=score, status=status)
    db.add(result)
    
    # Mark student exam as completed
    student_exam.status = "completed"
    
    db.commit()
    db.refresh(result)
    return result


def get_exam_questions(db: Session, exam_id: int):
    """Get all questions for an exam."""
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise ValueError("Exam not found")
    
    return [eq.question for eq in exam.exam_questions]
