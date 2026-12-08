
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import date

from app.auth import get_current_user

router = APIRouter(prefix="/expenses", tags=["Expenses"])

# Temporary in-memory storage
expenses = []
next_expense_id = 1


class ExpenseCreate(BaseModel):
    title: str
    amount: float
    category: str
    expense_date: date
    description: Optional[str] = None


class ExpenseUpdate(BaseModel):
    title: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None
    expense_date: Optional[date] = None
    description: Optional[str] = None


@router.post("/")
def create_expense(
    data: ExpenseCreate,
    current_user: dict = Depends(get_current_user)
):
    global next_expense_id

    expense = {
        "id": next_expense_id,
        "username": current_user["username"],
        **data.model_dump()
    }

    expenses.append(expense)
    next_expense_id += 1

    return expense


@router.get("/")
def get_expenses(current_user: dict = Depends(get_current_user)):
    return [
        expense for expense in expenses
        if expense["username"] == current_user["username"]
    ]


@router.get("/{expense_id}")
def get_expense(
    expense_id: int,
    current_user: dict = Depends(get_current_user)
):
    for expense in expenses:
        if expense["id"] == expense_id and expense["username"] == current_user["username"]:
            return expense

    raise HTTPException(status_code=404, detail="Expense not found")


@router.put("/{expense_id}")
def update_expense(
    expense_id: int,
    data: ExpenseUpdate,
    current_user: dict = Depends(get_current_user)
):
    for expense in expenses:
        if expense["id"] == expense_id and expense["username"] == current_user["username"]:
            updates = data.model_dump(exclude_unset=True)
            expense.update(updates)
            return expense

    raise HTTPException(status_code=404, detail="Expense not found")


@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    current_user: dict = Depends(get_current_user)
):
    for index, expense in enumerate(expenses):
        if expense["id"] == expense_id and expense["username"] == current_user["username"]:
            deleted = expenses.pop(index)
            return {
                "message": "Expense deleted successfully",
                "deleted_expense": deleted
            }

    raise HTTPException(status_code=404, detail="Expense not found")
