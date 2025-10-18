"""Integration test hitting the API endpoints using httpx.AsyncClient."""
import pytest
from httpx import AsyncClient, ASGITransport
from main import app
from database import Base, engine


@pytest.fixture(scope="function", autouse=True)
def setup_db():
    """Recreate tables before each test."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


@pytest.mark.asyncio
async def test_create_and_read_book():
    transport = ASGITransport(app=app)  # ✅ attach FastAPI app here
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # create
        resp = await ac.post("/items/", json={"title": "Test Book", "description": "desc"})
        assert resp.status_code == 201
        data = resp.json()
        book_id = data["id"]

        # read
        resp2 = await ac.get(f"/items/{book_id}")
        assert resp2.status_code == 200
        assert resp2.json()["title"] == "Test Book"

        # list
        resp3 = await ac.get("/items/")
        assert resp3.status_code == 200
        assert any(b["id"] == book_id for b in resp3.json())
