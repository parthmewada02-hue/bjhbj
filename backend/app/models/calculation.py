from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime
from app.core.constants import InsuranceType


class CalculationInput(BaseModel):
    insurance_type: InsuranceType
    age: int = Field(..., ge=0, le=120)
    coverage_amount: float = Field(..., gt=0)
    term_years: Optional[int] = Field(None, ge=1, le=50)
    additional_params: Optional[Dict[str, Any]] = None


class CalculationResult(BaseModel):
    premium: float
    total_cost: float
    monthly_payment: float
    risk_score: float = Field(..., ge=0, le=100)
    recommendations: Optional[str] = None


class CalculationResponse(BaseModel):
    id: Optional[int] = None
    input_data: CalculationInput
    result: CalculationResult
    calculated_at: datetime
    
    class Config:
        from_attributes = True
