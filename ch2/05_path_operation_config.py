""" Path Operation Configuration """

from fastapi import FastAPI, status
from pydantic import BaseModel
from sentry_sdk.envelope import Item

app = FastAPI()

class Item(BaseModel):
    name:str
    price:float

@app.post(
    "/items/",
    status_code=status.HTTP_201_CREATED,
    tags=["items"],
    summary="Create a new item",
    description="Creates an item and returns it",
    response_description="Item created",
    responses={
        404:{"description": "Not found"},
        402:{"description": "Validation Error"}
    }
)
async def create_item(item:Item):
    return {"id":1, **item.model_dump()}