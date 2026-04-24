from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello world"}

users = []

class User(BaseModel):
    id: int
    name: str

@app.post("/users")
def create_user(user: User):
    users.append(user)
    return user

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="Not found")

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for user in users:
        if user.id == user_id:
            users.remove(user)
            return {"message": "Deleted"}
    raise HTTPException(status_code=404, detail="Not found")