
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from app.auth import (
    authenticate_user,
    create_access_token,
    get_current_user
)

from app.expenses import router as expenses_router
from app.income import router as income_router
from app.summary import router as summary_router


app = FastAPI(
    title="Personal Expense Tracker API",
    description="API for managing personal income and expenses",
    version="1.0.0"
)


# Connect API routers
app.include_router(expenses_router)
app.include_router(income_router)
app.include_router(summary_router)


@app.get("/")
def home():
    return {
        "message": "Personal Expense Tracker API is running"
    }


@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    user = authenticate_user(
        form_data.username,
        form_data.password
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        data={"sub": user["username"]}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@app.get("/profile")
def profile(current_user: dict = Depends(get_current_user)):
    return {
        "message": "Login successful",
        "username": current_user["username"]
    }
