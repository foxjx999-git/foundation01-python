from pydantic import BaseModel, Field

class CreateLogRequest(BaseModel):
    topic: str = Field(..., min_length=1)
    minutes: int = Field(..., gt=0)
    summary: str = Field(..., min_length=1)

class UpdateLogRequest(BaseModel):
    topic: str = Field(..., min_length=1)
    minutes: int = Field(..., gt=0)
    summary: str = Field(..., min_length=1)

class LogResponse(BaseModel):
    id: str
    topic: str
    minutes: int
    summary: str
    created_at: str

class DeleteLogResponse(BaseModel):
    message: str
    deleted_id: str

