""" Query Parameters """

from fastapi import FastAPI

app = FastAPI()

#127.0.0.1:8000/items/?skip=1&limit=10&q=laptop
@app.get("/items")
async def read_items(
        skip: int = 0,
        limit: int = 10,
        q: str | None = None
):
    return {"skip": skip, "limit": limit, "q":q}
