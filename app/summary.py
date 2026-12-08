
from fastapi import APIRouter, Depends

from app.auth import get_current_user
from app.expenses import expenses
from app.income import income_records

router = APIRouter(prefix="/summary", tags=["Summary"])


@router.get("/")
def get_summary(current_user: dict = Depends(get_current_user)):

    username = current_user["username"]

    # Calculate total expenses
    total_expenses = sum(
        item["amount"]
        for item in expenses
        if item["username"] == username
    )

    # Calculate total income
    total_income = sum(
        item["amount"]
        for item in income_records
        if item["username"] == username
    )

    # Calculate balance
    balance = total_income - total_expenses

    return {
        "username": username,
        "total_income": round(total_income, 2),
        "total_expenses": round(total_expenses, 2),
        "balance": round(balance, 2)
    }
