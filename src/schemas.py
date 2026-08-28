from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class ResumeData(BaseModel):
    """
    Typed schema for structured resume extraction.
    Every Gemini extraction must satisfy this schema.
    """

    name: Optional[str] = None

    email: Optional[EmailStr] = None

    phone: Optional[str] = None

    job_title: Optional[str] = None

    company: Optional[str] = None

    experience_years: Optional[float] = Field(
        default=None,
        ge=0,
        description="Years of professional experience; must be non-negative."
    )

    skills: list[str] = Field(default_factory=list)

    education: list[str] = Field(default_factory=list)