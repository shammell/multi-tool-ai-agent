from pydantic import BaseModel, Field
from typing import List, Literal, Optional, Any
from datetime import datetime


class AgentRequest(BaseModel):
    workflow_type: Literal["parallel", "sequential"] = Field(default="sequential")
    tools: List[str] = Field(..., min_length=1)
    tool_inputs: List[dict] = Field(...)
    timeout_seconds: int = Field(default=30, ge=5, le=300)


class ToolResult(BaseModel):
    tool_name: str
    status: Literal["success", "error"]
    result: Optional[Any] = None
    error_message: Optional[str] = None
    execution_time_ms: float


class AgentResponse(BaseModel):
    status: Literal["success", "partial", "error"]
    workflow_type: str
    results: List[ToolResult]
    total_execution_time_ms: float
    memory_used_mb: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)
