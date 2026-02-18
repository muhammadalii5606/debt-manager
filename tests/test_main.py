import pytest
from httpx import AsyncClient, ASGITransport
from main import app
from fastapi_jwt_auth2.exceptions import MissingTokenError

@pytest.mark.asyncio
async def test_homepage():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Debt Manager API"}

@pytest.mark.asyncio
async def test_get_debts_unauthorized():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        with pytest.raises(MissingTokenError):
            await ac.get("/api/debts/")