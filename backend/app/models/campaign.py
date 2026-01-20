from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.core.constants import InsuranceType, CampaignStatus


class CampaignBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    insurance_type: InsuranceType
    target_audience: str
    budget: Optional[float] = None
    description: Optional[str] = None


class CampaignCreate(CampaignBase):
    pass


class CampaignUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    insurance_type: Optional[InsuranceType] = None
    target_audience: Optional[str] = None
    budget: Optional[float] = None
    description: Optional[str] = None
    status: Optional[CampaignStatus] = None


class CampaignResponse(CampaignBase):
    id: int
    status: CampaignStatus
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
