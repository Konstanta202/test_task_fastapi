from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.db import check_connection


@asynccontextmanager
async def lifespan(app: FastAPI):
    check_conn_db = await check_connection()
    if check_conn_db:
        print("Connection")
    else:
        print("NOT Connection")
    yield
    print("App shutdown")

app = FastAPI(lifespan=lifespan)


@app.get("/")
async def start():
    return {"MSG": "Start Work"}
