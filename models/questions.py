from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base
from sqlalchemy.orm import relationship

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    text = Column(String(500), nullable=False)

    subject = relationship("Subject", back_populates="questions")
    exam_questions = relationship("ExamQuestion", back_populates="question")