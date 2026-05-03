from pydantic import BaseModel, Field
from typing import Literal

class Passenger(BaseModel):
    Name: str = Field(..., json_schema_extra={"example": "Braund, Mr. Owen Harris"})

    Pclass: int = Field(..., ge=1, le=3, json_schema_extra={"example": 3})

    Sex: Literal["male", "female"]

    Age: int = Field(..., gt=0, json_schema_extra={"example": 24})

    SibSp: int = Field(..., ge=0, json_schema_extra={"example": 2})

    Parch: int = Field(..., ge=0, json_schema_extra={"example": 2})

    Fare: float = Field(..., ge=0, json_schema_extra={"example": 7.25})

    Embarked: Literal["C", "Q", "S"]