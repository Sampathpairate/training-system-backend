from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# Training Session schemas
class TrainingSessionBase(BaseModel):
    school_id: int
    session: str = Field(..., min_length=2)
    tpid: str = Field(..., min_length=1)
    tsid: str = Field(..., min_length=1)
    training_title: str = Field(..., min_length=1)
    participants_count: int = Field(..., ge=0)


class TrainingSessionCreate(TrainingSessionBase):
    pass


class TrainingSessionUpdate(BaseModel):
    training_title: Optional[str] = None
    participants_count: Optional[int] = Field(None, ge=0)
    session: Optional[str] = None


class TrainingSessionResponse(TrainingSessionBase):
    id: int
    uploaded_by: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# School schemas
class SchoolBase(BaseModel):
    school_name: str = Field(..., min_length=1)
    school_no: str = Field(..., min_length=1)
    umaffno: Optional[str] = None
    state: Optional[str] = None
    district: Optional[str] = None


class SchoolCreate(SchoolBase):
    pass


class SchoolUpdate(BaseModel):
    school_name: Optional[str] = None
    state: Optional[str] = None
    district: Optional[str] = None


class SchoolResponse(SchoolBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class SchoolDetailResponse(SchoolResponse):
    trainings: List[TrainingSessionResponse] = []
