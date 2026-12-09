import os
from decimal import Decimal

from dotenv import load_dotenv
from sqlalchemy import String, ForeignKey, Numeric, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, relationship, Session, selectinload, mapped_column

load_dotenv()

DATABESE_URL = os.getenv("DATABASE_URL", "postgres://postgres:postgres@localhost:5434/postgres")

engine = create_engine(DATABESE_URL)

class Base(DeclarativeBase):
    pass

class Product(Base):
    __tablename__ = "products"

    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(String(100))
    price:Mapped[Decimal] = mapped_column(Numeric(10,2))

    category_id:Mapped[int] = mapped_column(ForeignKey("categories.id"), index=True)

    category:Mapped["Category"] = relationship(back_populates="products")

class Category(Base):
    __tablename__ = "categories"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

    products:Mapped[list["Product"]] = relationship(back_populates="category")

Base.metadata.create_all(engine)

with Session(engine) as session, session.begin():
    if session.scalar(select(Category).limit(1)) is None:
        session.add_all([
            Category(name="Laptops", products=[
                Product(name="Lenovo", price=Decimal("1200")),
                Product(name="Dell", price=Decimal("1400")),
            ]),

            Category(name="RAM", products=[
                Product(name="DDR4", price=Decimal("120")),
                Product(name="DDR5", price=Decimal("240")),
            ]),

            Category(name="Monitor", products=[
                Product(name="HP 27", price=Decimal("200")),
                Product(name="Dell 27", price=Decimal("140")),
            ]),

        ])


with Session(engine) as session:
    categories = select(Category).options(selectinload(Category.products)).order_by(Category.id)

    for category in session.scalars(categories):
        print(f"{category.name}: {[p.name for p in category.products]}")

    laptop = session.scalar(select(Product).where(Product.name == "Lenovo"))
    print(f"Category: {laptop.category.name}")

