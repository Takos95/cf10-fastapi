""" Custom Exception handler """

from fastapi import FastAPI, status, Request
from fastapi.responses import JSONResponse

app = FastAPI()

class ItemNotFoundError(Exception):
    def __init__(self, item_id: int, status: int = status.HTTP_404_NOT_FOUND):
        self.item_id = item_id
        self.status = status

@app.exception_handler(Exception)
async def item_not_found_handler(request: Request, exc: ItemNotFoundError):
    return JSONResponse(
        status_code=exc.status,
        content={"detail":f'Item {exc.item_id} not found'}
    )

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    if item_id == 0:
        raise ItemNotFoundError(item_id)
    return {"item_id": item_id}

@app.get("/items/{item_id}/user/{user_id}")
async def read_item(item_id: int, user_id: int):
    if item_id == 0 or user_id == 0:
        raise ItemNotFoundError(status, item_id)
    return {"item_id": item_id}
