# Smart Expense Tracker API

A REST API to manage personal expenses, built with Python and FastAPI for the Diligent Software Engineering Apprenticeship 2026 Assignment.

## Features Included
- Add an expense
- View all expenses
- Filter expenses by category
- Calculate total expenses (overall and by category)
- Delete an expense
- **Bonus:** OpenAPI/Swagger interactive documentation (Available at `/docs`)
- **Bonus:** Monthly summary endpoint (`/expenses/summary/monthly`)

## Prerequisites
- Python 3.9+ installed on your system.

## How to Install Dependencies

1. Clone or download this repository.
2. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. Install dependencies using `pip`:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Server

Start the API server with Uvicorn:

```bash
uvicorn src.main:app --reload
```

The server will be available at `http://127.0.0.1:8000`.

**Interactive Documentation:**
Navigate to `http://127.0.0.1:8000/docs` in your browser to view the OpenAPI (Swagger) UI. You can test all the endpoints directly from this page!

## How to Run Tests

The test suite is built with `pytest` and covers all the required features and bonus endpoints. 

To run the tests, simply execute:

```bash
pytest tests/
```

To see more detailed output, you can run:

```bash
pytest -v tests/
```

## Data Storage
The application stores data in a local JSON file (`data.json`) created automatically in the root directory. For testing, a separate `test_data.json` file is used to avoid corrupting your actual data.
