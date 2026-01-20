from fastapi import APIRouter
from .campaign import router as campaign_router
from .calculation import router as calculation_router
from .image import router as image_router
from .creative import router as creative_router

api_router = APIRouter()

api_router.include_router(campaign_router)
api_router.include_router(calculation_router)
api_router.include_router(image_router)
api_router.include_router(creative_router)

__all__ = ["api_router"]
