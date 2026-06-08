"""Service layer for question management."""
from sqlalchemy.orm import Session
from models.questions import Question


def add_question(db: Session, subject_id: int, text: str):
    """Add a new question to a subject."""
    question = Question(subject_id=subject_id, text=text)
    db.add(question)
    db.commit()
    db.refresh(question)
    return question


def update_question(db: Session, qid: int, text: str):
    """Update a question's text."""
    question = db.query(Question).filter(Question.id == qid).first()
    if not question:
        raise ValueError(f"Question with ID {qid} not found")
    
    question.text = text
    db.commit()
    db.refresh(question)
    return question


def delete_question(db: Session, qid: int):
    """Delete a question."""
    question = db.query(Question).filter(Question.id == qid).first()
    if not question:
        raise ValueError(f"Question with ID {qid} not found")
    
    db.delete(question)
    db.commit()
    return {"deleted": qid}


def list_questions_by_subject(db: Session, subject_id: int):
    """Get all questions for a subject."""
    return db.query(Question).filter(Question.subject_id == subject_id).all()


def get_question_by_id(db: Session, question_id: int):
    """Get a question by ID."""
    return db.query(Question).filter(Question.id == question_id).first()
