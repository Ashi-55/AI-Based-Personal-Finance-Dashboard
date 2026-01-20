from pydantic import BaseModel
from datetime import date
from typing import Optional

class TransactionBase(BaseModel):
    title: str
    amount: float
    category: Optional[str] = None
    date: date
    type: str

class TransactionCreate(TransactionBase):
    pass

class Transaction(TransactionBase):
    id: int

    class Config:
        orm_mode = True
