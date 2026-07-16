from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.db import check_connection
from app.api.department import router as dep_router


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


app.include_router(dep_router, prefix="/v1")


@app.get("/")
async def start():
    return {"MSG": "Start Work"}
