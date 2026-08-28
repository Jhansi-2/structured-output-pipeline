from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field


class ResumeData(BaseModel):
    """Structured representation of resume information."""

    name: str = Field(
        description="Full name of the person"
    )

    email: Optional[EmailStr] = Field(
        default=None,
        description="Email address"
    )

    phone: Optional[str] = Field(
        default=None,
        description="Phone number"
    )

    job_title: Optional[str] = Field(
        default=None,
        description="Current or most recent job title"
    )

    company: Optional[str] = Field(
        default=None,
        description="Current or most recent company"
    )

    experience_years: Optional[float] = Field(
        default=None,
        ge=0,
        description="Total years of professional experience"
    )

    skills: List[str] = Field(
        default_factory=list,
        description="Technical and professional skills"
    )

    education: List[str] = Field(
        default_factory=list,
        description="Educational qualifications"
    )