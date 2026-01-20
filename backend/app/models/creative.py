from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, Dict, Any
from datetime import datetime
from app.core.constants import CreativeFormat, ImageStyle


class ImageGenerationRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=2000)
    style: ImageStyle = ImageStyle.PROFESSIONAL
    width: int = Field(default=1024, ge=256, le=2048)
    height: int = Field(default=1024, ge=256, le=2048)
    additional_params: Optional[Dict[str, Any]] = None


class ImageGenerationResponse(BaseModel):
    image_url: str
    prompt: str
    style: ImageStyle
    width: int
    height: int
    generated_at: datetime
    
    class Config:
        from_attributes = True


class CreativeCompositionRequest(BaseModel):
    campaign_id: int
    format: CreativeFormat
    image_url: Optional[str] = None
    headline: Optional[str] = Field(None, max_length=100)
    body_text: Optional[str] = Field(None, max_length=500)
    call_to_action: Optional[str] = Field(None, max_length=50)
    additional_elements: Optional[Dict[str, Any]] = None


class CreativeCompositionResponse(BaseModel):
    id: int
    campaign_id: int
    format: CreativeFormat
    image_url: Optional[str] = None
    headline: Optional[str] = None
    body_text: Optional[str] = None
    call_to_action: Optional[str] = None
    final_creative_url: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
