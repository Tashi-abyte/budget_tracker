from pydantic import BaseModel
from typing import List, Optional

class ExpensesCreate(BaseModel):
    description:str
    amount:float

class Expense(ExpensesCreate):
    id : int
    trip_id: int

class TripCreate(BaseModel):
    destination:str

class Trip(TripCreate):
    id:int




    class Config:
        from_attributes=True