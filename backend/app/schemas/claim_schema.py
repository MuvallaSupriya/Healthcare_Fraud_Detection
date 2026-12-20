from pydantic import BaseModel, Field
from datetime import date
from decimal import Decimal
from typing import Optional


class ClaimCreate(BaseModel):

    claim_id: str
    patient_ref: str
    provider_ref: str

    service_date: date
    diagnosis_code: str
    procedure_code: str

    billed_amount: Decimal = Field(gt=0)
    number_of_units: int = Field(gt=0)

    submission_date: date

    fraud_flag: Optional[int] = None
class ClaimUpdate(BaseModel):

    billed_amount: Decimal = Field(gt=0)
class ClaimPrediction(BaseModel):

    claim_id: str
    billed_amount: Decimal = Field(gt=0)
    number_of_units: int = Field(gt=0)

    service_date: date
    submission_date: date

    diagnosis_code: str
    procedure_code: str