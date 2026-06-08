from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from database import Base
from sqlalchemy.orm import relationship
from datetime import datetime

class StudentExam(Base):
    __tablename__ = "student_exams"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    exam_id = Column(Integer, ForeignKey("exams.id"))
    status = Column(String(50), default="started")
    started_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("User", back_populates="student_exams")
    exam = relationship("Exam", back_populates="student_exams")