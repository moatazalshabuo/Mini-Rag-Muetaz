from fastapi import FastAPI,APIRouter,Depends
from helpers.config import get_setting,Settings
base_route = APIRouter(
    prefix='/api/v1'
)

@base_route.get('')
async def index(setting:Settings = Depends(get_setting)):
    settings = get_setting()
    app_name = settings.APP_NAME
    app_version = settings.APP_VERSION

    return{
        'app_name':app_name,
        'version':app_version
        }