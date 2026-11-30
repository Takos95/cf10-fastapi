""" Nested Models """

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
# {
#     "name":"Laptop",
#     "price": 500.00,
#     "images": [
#         {"url": "https://ex1.com/pic1.jpg", "name": "laptop1"},
#         {"url": "https://ex2.com/pic2.jpg", "name": "laptop2"}
#      ]
# }

class Image(BaseModel):
    url:str
    name:str

class Item(BaseModel):
    name:str
    price:float
    images:list[Image]=[]

@app.post("/items/")
async def create_item(item:Item):
    return item