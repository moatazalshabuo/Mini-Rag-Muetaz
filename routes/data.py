from fastapi import FastAPI,APIRouter,UploadFile,status,Depends
from fastapi.responses import JSONResponse
from controller import DataController,ProjectController
from helper.config import get_settig,Setting
import aiofiles
import os 
data_route = APIRouter(
    prefix='/api/v1/data',
    tags=['api_v1','data']
)

@data_route.post('/upload/{project_id}')
async def upload_file(project_id:str,file:UploadFile,settings:Setting = Depends(get_settig)):
    print(file.content_type)
    is_valid,message = DataController().validate_file_upload(file)

    if not is_valid:
        
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={'message':message}
        )
   
    project_file = ProjectController().get_project_dir(project_id)

    file_path = os.path.join(project_file,file.filename)

    async with aiofiles.open(file_path,'wb') as f:
        while chunk := await file.read(settings.CHUNK_NUM):
            await f.write(chunk)

    JSONResponse(
        status_code=status.HTTP_200_OK,
        content={'message':message}
    )