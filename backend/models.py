from pydantic import BaseModel
from typing import Optional


class ReportInput(BaseModel):
    student_name: str
    grade: str
    subject: str
    report_month: str
    monthly_progress: str
    test_score: Optional[str] = None
    total_classes: int
    attendance: int
    teacher_note: str
    additional_note: Optional[str] = None


class ReportResponse(BaseModel):
    report_text: str


class PdfRequest(BaseModel):
    student_name: str
    grade: str
    subject: str
    report_month: str
    total_classes: int
    attendance: int
    report_text: str
