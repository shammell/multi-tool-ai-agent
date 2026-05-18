from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class SearchInput(BaseModel):
    query: str = Field(..., min_length=1, max_length=500)
    max_results: int = Field(default=5, ge=1, le=20)


class SearchResult(BaseModel):
    title: str
    link: str
    body: str = Field(max_length=1024)


class SearchOutput(BaseModel):
    query: str
    results: List[SearchResult]
    total_results: int
    sanitized_text: str = Field(max_length=5120)


class DatabaseInput(BaseModel):
    operation: str = Field(..., pattern="^(insert|select|update|delete)$")
    table: str = Field(..., min_length=1, max_length=50)
    data: Optional[dict] = None
    where_clause: Optional[str] = None


class DatabaseOutput(BaseModel):
    operation: str
    table: str
    rows_affected: int
    rows_returned: Optional[List[dict]] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class EmailInput(BaseModel):
    recipient: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    subject: str = Field(..., min_length=1, max_length=200)
    body: str = Field(..., min_length=1, max_length=10000)
    html_body: Optional[str] = None


class EmailOutput(BaseModel):
    status: str = Field(..., pattern="^(sent|failed)$")
    recipient: str
    subject: str
    message: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
