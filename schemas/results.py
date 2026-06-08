"""Schemas for results/grades."""
from pydantic import BaseModel
from datetime import datetime


class ResultResponse(BaseModel):
    id: int
    student_id: int
    exam_id: int
    score: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class ExamHistoryResponse(BaseModel):
    id: int
    student_id: int
    exam_id: int
    score: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
