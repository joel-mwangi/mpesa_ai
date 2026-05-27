# models.py — Pydantic schemas for request/response validation

from pydantic import BaseModel
from typing import List


class Category(BaseModel):
    name: str
    total_kes: float


class AnalysisResult(BaseModel):
    categories: List[Category]
    total_spent_kes: float
    financial_leak_insight: str


class UserSession(BaseModel):
    user_id: str
    phone: str
    has_paid: bool = False
    payment_tracking_id: str | None = None


class PayRequest(BaseModel):
    phone: str  # Format: 2547XXXXXXXX


class ChatRequest(BaseModel):
    question: str
    statement_context: str  # Raw extracted text passed back from frontend session
