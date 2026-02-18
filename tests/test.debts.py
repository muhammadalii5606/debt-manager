import pytest
from httpx import AsyncClient
from main import app

@pytest.mark.asyncio
async def test_root():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Debt Manager API-ga xush kelibsiz!"}

@pytest.mark.asyncio
async def test_create_debt_unauthorized():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/api/debts/", json={
            "debt_type": "owed_to",
            "person_name": "Ali",
            "amount": 50000,
            "currency": "UZS",
            "date_incurred": "2024-06-06T12:00:00"
        })
    assert response.status_code == 401