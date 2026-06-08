from sqlalchemy import Column, Integer, String
from database import Base
from sqlalchemy.orm import relationship

class Exam(Base):
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    duration = Column(Integer, nullable=False)  # minutes
    passing_marks = Column(Integer, nullable=False)

    exam_questions = relationship("ExamQuestion", back_populates="exam")
    student_exams = relationship("StudentExam", back_populates="exam")
    results = relationship("Result", back_populates="exam")