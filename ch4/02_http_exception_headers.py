""" HTTP Exception with headers """

from fastapi import FastAPI, HTTPException, status

app = FastAPI()

@app.get("/protected")
async def protected():
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHENTICATED,
        detail="Not Authenticated...",
        headers={"WWW-Authenticated": "Bearer"},
    )