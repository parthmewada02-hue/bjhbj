from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.creative import ImageGenerationRequest, ImageGenerationResponse
from app.services.image_service import image_service

router = APIRouter(prefix="/generate-image", tags=["image"])


@router.post("", response_model=dict, status_code=status.HTTP_200_OK)
async def generate_image(
    request: ImageGenerationRequest,
    db: Session = Depends(get_db)
):
    """
    Generate image using AI.
    This is a placeholder implementation.
    """
    return {"status": "not implemented", "path": "/generate-image"}
