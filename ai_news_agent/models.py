from datetime import datetime
from pydantic import BaseModel, HttpUrl, Field, AwareDatetime
class RawItem(BaseModel):
    title: str = Field(min_length=3,max_length=500)
    url: HttpUrl
    source: str
    published: AwareDatetime
    snippet: str = Field(max_length=5000)
class Story(BaseModel):
    headline: str = Field(min_length=5,max_length=180)
    what_happened: str = Field(min_length=20,max_length=450)
    why_it_matters: str = Field(min_length=20,max_length=450)
    ids: list[int] = Field(min_length=1,max_length=5)
    impact: int = Field(ge=0,le=5)
    novelty: int = Field(ge=0,le=3)
    evidence: int = Field(ge=0,le=2)
    hype: int = Field(ge=0,le=3)
    reason: str = Field(max_length=180)
class Digest(BaseModel):
    tldr: list[str] = Field(min_length=3,max_length=3)
    stories: list[Story] = Field(min_length=1,max_length=10)
    tool_id: int | None = None
