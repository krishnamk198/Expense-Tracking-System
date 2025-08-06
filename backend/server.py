from datetime import date
from typing import List

import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
import db_helper

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class DateRange(BaseModel):
    start_date: date
    end_date: date

app = FastAPI()

@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expense(expense_date: date):
    expenses = db_helper.fetch_expenses_for_date(expense_date)
    print(expenses)
    return expenses


@app.post("/expenses/{expense_date}")
def add_or_update_expenses(expense_date: date, expenses: List[Expense]):
    db_helper.delete_expenses_for_date(expense_date)
    for expense in expenses:
        # print(expense)
        # print(expense.amount)
        db_helper.insert_expense(expense_date, expense.amount, expense.category, expense.notes)

    # expenses = db_helper.fetch_expenses_for_date(expense_date)
    # print(expenses)
    return {"Message": "Expenses added,updated successfully"}



@app.post("/analytics/")
def get_analytics(date_range: DateRange):
    data = db_helper.fetch_expense_summary(date_range.start_date, date_range.end_date)
    if data is None:
        return {"Message": "No data found"}
    total = sum([row['total'] for row in data])
    breakdown = {}
    for row in data:
        percentage = (row['total'] / total) * 100 if total > 0 else 0
        breakdown[row['category']] = {
            'total': row['total'],
            'percentage': percentage
        }

    return breakdown