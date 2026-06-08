from sqlalchemy import Column, Integer, String
from database import Base
from sqlalchemy.orm import relationship

class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)

    questions = relationship("Question", back_populates="subject")