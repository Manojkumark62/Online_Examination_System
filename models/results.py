from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from database import Base
from sqlalchemy.orm import relationship
from datetime import datetime

class Result(Base):
    __tablename__ = "results"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    exam_id = Column(Integer, ForeignKey("exams.id"))
    score = Column(Integer, nullable=False)
    status = Column(String(50))  # Pass/Fail
    created_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("User", back_populates="results")
    exam = relationship("Exam", back_populates="results")