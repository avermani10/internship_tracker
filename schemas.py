from enum import Enum
from datetime import datetime
from pydantic import BaseModel, validator
from typing import Optional

class ApplicationStatus(str, Enum):
    Applied = "Applied"
    OA = "OA"
    Interview = "Interview"
    Offer = "Offer"
    Rejected = "Rejected"
    Ghosted = "Ghosted"

class ApplicationBase(BaseModel):
    company: Optional[str] = None
    role: Optional[str] = None
    status: Optional[ApplicationStatus] = None
    deadline: Optional[str] = None
    location: Optional[str] = None
    notes: Optional[str] = None

    @validator("company")
    def company_must_not_be_empty(cls, value):
        if value is None:
            return value
        if not value.strip():
            raise ValueError("company is required")
        return value

    @validator("role")
    def role_must_not_be_empty(cls, value):
        if value is None:
            return value
        if not value.strip():
            raise ValueError("role is required")
        return value

    @validator("status")
    def status_must_be_valid(cls, value):
        if value is None:
            return value
        return value

class ApplicationCreate(ApplicationBase):
    company: str
    role: str
    status: ApplicationStatus

class ApplicationUpdate(ApplicationBase):
    pass

class ApplicationResponse(BaseModel):
    id: int
    company: str
    role: str
    status: str
    deadline: Optional[str] = None
    location: Optional[str] = None
    notes: Optional[str] = None
    created_at: datetime

    class Config:
        orm_mode = True
