from fastapi import APIRouter, HTTPException, Query, status
from typing import List, Optional
from collections import defaultdict
from ..models import Expense, ExpenseCreate, TotalExpenses, CategoryTotal
from ..database import db
from datetime import date

router = APIRouter(
    prefix="/expenses",
    tags=["expenses"]
)

@router.post("/", response_model=Expense, status_code=status.HTTP_201_CREATED)
def create_expense(expense: ExpenseCreate):
    """
    Add a new expense.
    """
    return db.add(expense)

@router.get("/", response_model=List[Expense])
def get_expenses(category: Optional[str] = Query(None, description="Filter by category")):
    """
    View all expenses or filter by category.
    """
    expenses = db.get_all()
    if category:
        expenses = [e for e in expenses if e.category.lower() == category.lower()]
    return expenses

@router.get("/totals", response_model=TotalExpenses)
def calculate_totals():
    """
    Calculate total expenses (overall and by category).
    """
    expenses = db.get_all()
    overall_total = 0.0
    category_totals_dict = defaultdict(float)

    for e in expenses:
        overall_total += e.amount
        category_totals_dict[e.category] += e.amount
    
    by_category = [
        CategoryTotal(category=cat, total=tot)
        for cat, tot in category_totals_dict.items()
    ]
    
    return TotalExpenses(
        overall_total=overall_total,
        by_category=by_category
    )

@router.get("/summary/monthly")
def monthly_summary(
    year: int = Query(..., description="Year of the summary"), 
    month: int = Query(..., ge=1, le=12, description="Month of the summary (1-12)")
):
    """
    Bonus: Get a monthly summary of expenses.
    """
    expenses = db.get_all()
    monthly_expenses = [
        e for e in expenses 
        if e.date.year == year and e.date.month == month
    ]
    
    total = sum(e.amount for e in monthly_expenses)
    
    return {
        "year": year,
        "month": month,
        "total_expenses": total,
        "count": len(monthly_expenses),
        "expenses": monthly_expenses
    }

@router.delete("/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id: str):
    """
    Delete an expense by ID.
    """
    success = db.delete(expense_id)
    if not success:
        raise HTTPException(status_code=404, detail="Expense not found")
    return None
