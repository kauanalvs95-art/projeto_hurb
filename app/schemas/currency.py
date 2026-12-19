from decimal import Decimal
from pydantic import BaseModel, Field, StringConstraints, model_validator, ConfigDict
from typing import Annotated
from datetime import datetime

from app.models.currency import CurrencyType 

class CurrencyCreate (BaseModel): 
    code: Annotated[str, StringConstraints(max_length=20, min_length=1, strip_whitespace=True, to_upper=True)]
    name: Annotated[str, StringConstraints(max_length=100, min_length=1)]
    type: CurrencyType
    rate: Decimal | None = Field(default=None, gt=0, description="The exchange rate of the currency. Must be greater than 0 if provided.")

    @model_validator(mode="after")
    def validate_rate(self):
        if self.type == CurrencyType.FICTITIOUS and self.rate is None:
            raise ValueError("FICTITIOUS currencies require a rate.")
        if self.type == CurrencyType.REAL and self.rate is not None:
            raise ValueError("Rate must be greater than 0 for REAL currencies.")
        return self
    
class CurrencyResponse (BaseModel):
    id: int
    code: str
    name: str
    type: CurrencyType
    rate: Decimal | None 
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes = True,
    )