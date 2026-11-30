""" Basic Model """

from pydantic import BaseModel

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float | int
    tax: float | None = None

item = Item(name="Laptop", price=10)
print(item.name)
print(item.price)
print(item.model_dump())

itemSecond = Item(name="RAM", price="20")
print(itemSecond.model_dump())