""" Route Order """

from fastapi import FastAPI

app = FastAPI()

@app.get("/user/me")
async def read_user_me():
    return {"username": "current user"}

@app.get("/users/{username}")
async def read_item(username:str):
    return {"username": username}

