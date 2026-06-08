from sqlalchemy import Column, ForeignKey, Integer, String, DateTime
from database import Base
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    role = relationship("Role", back_populates="users")

    student_exams = relationship("StudentExam", back_populates="student")
    results = relationship("Result", back_populates="student")
