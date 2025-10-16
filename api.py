from fastapi import FastAPI
from todo import todo_router
from model import Todo
app = FastAPI()
@app.get("/")
async def welcome() -> dict:return { "message": "Welcome to student Giztdinova Zarina's CRUD app!"}
app.include_router(todo_router)