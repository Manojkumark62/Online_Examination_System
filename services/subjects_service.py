"""Service layer for subject management."""
from sqlalchemy.orm import Session
from models.subjects import Subject


def create_subject(db: Session, name: str):
    """Create a new subject."""
    existing = db.query(Subject).filter(Subject.name == name).first()
    if existing:
        raise ValueError(f"Subject '{name}' already exists")
    
    subject = Subject(name=name)
    db.add(subject)
    db.commit()
    db.refresh(subject)
    return subject


def get_all_subjects(db: Session):
    """Get all subjects."""
    return db.query(Subject).all()


def get_subject_by_id(db: Session, subject_id: int):
    """Get subject by ID."""
    return db.query(Subject).filter(Subject.id == subject_id).first()


def update_subject(db: Session, subject_id: int, name: str):
    """Update subject name."""
    subject = db.query(Subject).filter(Subject.id == subject_id).first()
    if not subject:
        raise ValueError(f"Subject with ID {subject_id} not found")
    
    subject.name = name
    db.commit()
    db.refresh(subject)
    return subject


def delete_subject(db: Session, subject_id: int):
    """Delete a subject."""
    subject = db.query(Subject).filter(Subject.id == subject_id).first()
    if not subject:
        raise ValueError(f"Subject with ID {subject_id} not found")
    
    db.delete(subject)
    db.commit()
    return {"deleted": subject_id}
