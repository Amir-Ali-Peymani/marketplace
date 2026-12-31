"""Create the tables and add one sample product.

Run once:  python seed.py
(Later this is replaced by Alembic migrations.)
"""
from decimal import Decimal

from sqlalchemy import select

from app.database import Base, SessionLocal, engine
from app.models import Product

Base.metadata.create_all(engine)

with SessionLocal() as db:
    if db.scalar(select(Product).limit(1)) is None:
        db.add(
            Product(
                name="Handmade Ceramic Mug",
                description="A 350 ml stoneware mug, glazed by hand.",
                price=Decimal("24.99"),
                stock=12,
            )
        )
        db.commit()
        print("Added the first product.")
    else:
        print("Products already exist; nothing to do.")
