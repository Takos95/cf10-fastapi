""" CRUD Operations """

import os
from datetime import datetime
from decimal import Decimal

from dotenv import load_dotenv
from sqlalchemy import create_engine, String, Numeric, DateTime, func, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

class Base(DeclarativeBase):
    pass



class Item(Base):
    __tablename__ = "item"

    id:Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100), index=True)

    description: Mapped[str] = mapped_column(String(500))

    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now())


Base.metadata.create_all(engine)
print("table created")

#Create
with Session(engine) as session, session.begin():
    item = Item(name="RAM", description="64GB DDR5", price=Decimal("270.99"))

    session.add(item)

    session.flush()

    created_id = item.id

    #session.commit() κανει μονο του commit οπως και rollback σε περιπτωση error
input("Press Enter to continue...")

#Read
with Session(engine) as session:
    items = session.scalars(select(Item).order_by(Item.id)).all()
    for i in items:
        print(i.id, i.name, i.description, i.price, i.created_at)
input("Press Enter to continue...")



#Update
with Session(engine) as session, session.begin():
    item = session.get(Item, created_id)

    if item:
        item.price = Decimal("250.90")
        print(f"Updated price: {item.price}")
    else:
        print(f"Item {created_id} not found")
input("Press Enter to continue...")



#Delete
with Session(engine) as session, session.begin():
    item = session.get(Item, created_id)
    if item:
        session.delete(item)
        print(f"Deleted item: {item.id}")
    else:
        print(f"Item {created_id} not found")
input("Press Enter to continue...")
