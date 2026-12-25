from pydantic import BaseModel, Field, ConfigDict
from datetime import date as Date


class Expense(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1)
    amount: float = Field(gt=0, allow_inf_nan=False)
    category: str = Field(min_length=1)
    date: Date