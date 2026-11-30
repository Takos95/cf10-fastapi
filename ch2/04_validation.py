""" Validation """
from http.client import HTTPException
from typing import Annotated

from docutils.nodes import description
from fastapi import FastAPI, Path, Query, HTTPException

app = FastAPI()

@app.get("/items/{item_id}")
async def read_items(
        item_id:Annotated[int, Path(ge=0, description="Item ID")],                #ge: greater or equal
        q: Annotated[str | None, Query(
            min_length=3,
            max_length=10,
            description="Query String")] ):
    if item_id == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "q": q}
