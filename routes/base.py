from fastapi import FastAPI,APIRouter,Depends
from helper.config import get_settig,Setting
base_route = APIRouter(
    prefix='/api/v1'
)

@base_route.get('/')
async def index(setting:Setting = Depends(get_settig)):
    setting = get_settig()
    return{'app name':setting.APP_NAME,'-v':setting.APP_VERSION}