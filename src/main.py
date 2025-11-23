from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv('.env')
from motor.motor_asyncio import AsyncIOMotorClient
from routes import base,data
from helpers.config import get_setting 
from contextlib import asynccontextmanager



@asynccontextmanager
async def lifespan(app:FastAPI):
    print('test')
    setting = get_setting()
    print(setting.MANGODB_URL)
    app.mango_conn = AsyncIOMotorClient(setting.MANGODB_URL)
    app.db_client = app.mango_conn[setting.MANGODB_DATABASE]
    
    yield

    app.mango_conn.close()

app = FastAPI(lifespan=lifespan)

app.include_router(base.base_route)
app.include_router(data.data_route)
