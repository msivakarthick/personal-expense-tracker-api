
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import date

from app.auth import get_current_user

router = APIRouter(prefix="/income", tags=["Income"])

# Temporary in-memory storage
income_records = []
next_income_id = 1


class IncomeCreate(BaseModel):
    title: str
    amount: float
    category: str
    income_date: date
    description: Optional[str] = None


class IncomeUpdate(BaseModel):
    title: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None
    income_date: Optional[date] = None
    description: Optional[str] = None


@router.post("/")
def create_income(
    data: IncomeCreate,
    current_user: dict = Depends(get_current_user)
):
    global next_income_id

    record = {
        "id": next_income_id,
        "username": current_user["username"],
        **data.model_dump()
    }

    income_records.append(record)
    next_income_id += 1

    return record


@router.get("/")
def get_income(current_user: dict = Depends(get_current_user)):
    return [
        record for record in income_records
        if record["username"] == current_user["username"]
    ]


@router.get("/{income_id}")
def get_single_income(
    income_id: int,
    current_user: dict = Depends(get_current_user)
):
    for record in income_records:
        if record["id"] == income_id and record["username"] == current_user["username"]:
            return record

    raise HTTPException(status_code=404, detail="Income record not found")


@router.put("/{income_id}")
def update_income(
    income_id: int,
    data: IncomeUpdate,
    current_user: dict = Depends(get_current_user)
):
    for record in income_records:
        if record["id"] == income_id and record["username"] == current_user["username"]:
            updates = data.model_dump(exclude_unset=True)
            record.update(updates)
            return record

    raise HTTPException(status_code=404, detail="Income record not found")


@router.delete("/{income_id}")
def delete_income(
    income_id: int,
    current_user: dict = Depends(get_current_user)
):
    for index, record in enumerate(income_records):
        if record["id"] == income_id and record["username"] == current_user["username"]:
            deleted = income_records.pop(index)

            return {
                "message": "Income deleted successfully",
                "deleted_income": deleted
            }

    raise HTTPException(status_code=404, detail="Income record not found")
