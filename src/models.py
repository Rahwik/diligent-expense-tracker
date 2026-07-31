from pydantic import BaseModel, Field
import datetime
from typing import Optional, List

class ExpenseBase(BaseModel):
    title: str
    amount: float = Field(..., gt=0)
    category: str
    date: datetime.date

class ExpenseCreate(ExpenseBase):
    pass

class Expense(ExpenseBase):
    id: str

class ExpenseUpdate(BaseModel):
    title: Optional[str] = None
    amount: Optional[float] = Field(None, gt=0)
    category: Optional[str] = None
    date: Optional[datetime.date] = None

class CategoryTotal(BaseModel):
    category: str
    total: float

class TotalExpenses(BaseModel):
    overall_total: float
    by_category: List[CategoryTotal]
