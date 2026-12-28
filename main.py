from fastapi import FastAPI
from db import Base, engine
from user.router import task_route

app = FastAPI()

Base.metadata.create_all(engine)

app.include_router(task_route)

@app.get('/')
def testApi():
    return "Success full Setup"