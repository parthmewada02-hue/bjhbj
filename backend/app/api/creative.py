from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.creative import CreativeCompositionRequest, CreativeCompositionResponse
from app.services.composition_service import composition_service

router = APIRouter(tags=["creative"])


@router.post("/compose-creative", response_model=dict, status_code=status.HTTP_200_OK)
async def compose_creative(
    request: CreativeCompositionRequest,
    db: Session = Depends(get_db)
):
    """
    Compose final creative with image and text elements.
    This is a placeholder implementation.
    """
    return {"status": "not implemented", "path": "/compose-creative"}


@router.get("/creatives/{id}", response_model=dict, status_code=status.HTTP_200_OK)
async def get_creative(id: int, db: Session = Depends(get_db)):
    """
    Get creative by ID.
    This is a placeholder implementation.
    """
    return {"status": "not implemented", "path": f"/creatives/{id}"}
