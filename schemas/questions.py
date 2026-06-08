"""Schemas for question management."""
from pydantic import BaseModel


class QuestionCreate(BaseModel):
    subject_id: int
    text: str


class QuestionUpdate(BaseModel):
    id: int
    text: str


class QuestionResponse(BaseModel):
    id: int
    subject_id: int
    text: str

    class Config:
        from_attributes = True
