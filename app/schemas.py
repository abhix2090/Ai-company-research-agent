
from typing import Optional
from pydantic import BaseModel, Field, HttpUrl


class ContactPoint(BaseModel):
    email: str
    source_url: str


class LeadershipMember(BaseModel):
    name: str
    title: str
    linkedin_url: Optional[str] = None
    source_url: str


class CompanyResearch(BaseModel):
    domain: str

    company_overview: str

    target_audience: list[str] = Field(
        default_factory=list
    )

    contact_emails: list[ContactPoint] = Field(
        default_factory=list
    )

    leadership: list[LeadershipMember] = Field(
        default_factory=list
    )

    confidence_score: float = Field(
        ge=0.0,
        le=1.0
    )

    sources: list[str] = Field(
        default_factory=list
    )

    status: str = "success"
    errors: list[str] = Field(
        default_factory=list
    )
