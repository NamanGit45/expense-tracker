from fastapi import FastAPI
from app.routers import categories, demo, expenses, health

app = FastAPI(title="Expense Tracker API", version="1.0.0")

app.include_router(demo.router)
app.include_router(health.router)
app.include_router(categories.router)
app.include_router(expenses.router)
