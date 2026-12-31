"""API tests. They run on a temporary SQLite database, so no MySQL is needed."""
import os
from decimal import Decimal

os.environ["DATABASE_URL"] = "sqlite://"  # in-memory, set before the app is imported

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.models import Product

engine = create_engine(
    "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
)
TestingSession = sessionmaker(bind=engine, expire_on_commit=False)


def override_get_db():
    with TestingSession() as db:
        yield db


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def fresh_db():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    with TestingSession() as db:
        db.add_all([
            Product(name="Mug", price=Decimal("24.99"), stock=3),
            Product(name="Hidden", price=Decimal("5.00"), stock=1, is_active=False),
        ])
        db.commit()


def test_health():
    assert client.get("/api/health").json() == {"status": "ok"}


def test_list_shows_only_active_products():
    data = client.get("/api/products").json()
    assert [p["name"] for p in data] == ["Mug"]
    assert data[0]["price"] == "24.99"  # exact decimal, not a float


def test_get_one_product():
    assert client.get("/api/products/1").json()["name"] == "Mug"


def test_inactive_or_missing_product_is_404():
    assert client.get("/api/products/2").status_code == 404
    assert client.get("/api/products/999").status_code == 404
