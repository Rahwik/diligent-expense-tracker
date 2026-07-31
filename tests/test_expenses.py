def test_create_expense(client):
    response = client.post(
        "/expenses/",
        json={
            "title": "Groceries",
            "amount": 50.5,
            "category": "Food",
            "date": "2026-07-31"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Groceries"
    assert data["amount"] == 50.5
    assert data["category"] == "Food"
    assert data["date"] == "2026-07-31"
    assert "id" in data

def test_get_expenses(client):
    # Add an expense first
    client.post("/expenses/", json={"title": "A", "amount": 10, "category": "Food", "date": "2026-07-31"})
    
    response = client.get("/expenses/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "A"

def test_filter_expenses_by_category(client):
    client.post("/expenses/", json={"title": "A", "amount": 10, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses/", json={"title": "B", "amount": 20, "category": "Transport", "date": "2026-07-31"})

    # Test Food
    response = client.get("/expenses/?category=Food")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["category"] == "Food"

    # Test Transport
    response = client.get("/expenses/?category=Transport")
    data = response.json()
    assert len(data) == 1
    assert data[0]["category"] == "Transport"

def test_calculate_totals(client):
    client.post("/expenses/", json={"title": "A", "amount": 10.5, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses/", json={"title": "B", "amount": 20.0, "category": "Transport", "date": "2026-07-31"})
    client.post("/expenses/", json={"title": "C", "amount": 15.0, "category": "Food", "date": "2026-07-31"})

    response = client.get("/expenses/totals")
    assert response.status_code == 200
    data = response.json()
    
    assert data["overall_total"] == 45.5
    
    # Check by category
    categories = {item["category"]: item["total"] for item in data["by_category"]}
    assert categories.get("Food") == 25.5
    assert categories.get("Transport") == 20.0

def test_delete_expense(client):
    # Create
    create_resp = client.post("/expenses/", json={"title": "A", "amount": 10, "category": "Food", "date": "2026-07-31"})
    expense_id = create_resp.json()["id"]

    # Delete
    delete_resp = client.delete(f"/expenses/{expense_id}")
    assert delete_resp.status_code == 204

    # Verify deleted
    get_resp = client.get("/expenses/")
    assert len(get_resp.json()) == 0

def test_delete_nonexistent_expense(client):
    delete_resp = client.delete("/expenses/invalid-id")
    assert delete_resp.status_code == 404

def test_monthly_summary(client):
    client.post("/expenses/", json={"title": "A", "amount": 10, "category": "Food", "date": "2026-07-15"})
    client.post("/expenses/", json={"title": "B", "amount": 20, "category": "Transport", "date": "2026-07-20"})
    client.post("/expenses/", json={"title": "C", "amount": 30, "category": "Food", "date": "2026-08-01"})

    response = client.get("/expenses/summary/monthly?year=2026&month=7")
    assert response.status_code == 200
    data = response.json()
    
    assert data["year"] == 2026
    assert data["month"] == 7
    assert data["total_expenses"] == 30.0
    assert data["count"] == 2
    assert len(data["expenses"]) == 2
