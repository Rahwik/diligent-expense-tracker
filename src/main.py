from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from .routers import expenses

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A REST API to manage personal expenses.",
    version="1.0.0",
)

app.include_router(expenses.router)

@app.get("/", include_in_schema=False)
def root():
    """
    Redirect root to API documentation.
    """
    return RedirectResponse(url='/docs')
