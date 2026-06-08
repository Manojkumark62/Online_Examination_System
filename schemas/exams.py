"""Schemas for exam management."""
from pydantic import BaseModel
from typing import List


class ExamCreate(BaseModel):
    name: str
    duration: int
    passing_marks: int


class ExamAssign(BaseModel):
    exam_id: int
    question_ids: List[int]


class ExamResponse(BaseModel):
    id: int
    name: str
    duration: int
    passing_marks: int

    class Config:
        from_attributes = True
