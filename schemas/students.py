"""Schemas for student exam operations."""
from pydantic import BaseModel
from typing import Dict


class ExamStartRequest(BaseModel):
    exam_id: int


class ExamSubmitRequest(BaseModel):
    exam_id: int
    score: int


class ExamSubmitResponse(BaseModel):
    id: int
    student_id: int
    exam_id: int
    score: int
    status: str

    class Config:
        from_attributes = True


class StudentExamResponse(BaseModel):
    id: int
    student_id: int
    exam_id: int
    status: str

    class Config:
        from_attributes = True
