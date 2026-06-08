"""Schemas for reports and statistics."""
from pydantic import BaseModel


class TopScorer(BaseModel):
    student_id: int
    exam_id: int
    score: int
    status: str

    class Config:
        from_attributes = True


class SubjectPerformance(BaseModel):
    subject_id: int
    avg_score: float
    total_attempts: int


class ExamStatistics(BaseModel):
    exam_id: int
    avg_score: float
    total_attempts: int
    passing_count: int
    failing_count: int
