from fastapi import FastAPI,APIRouter,UploadFile,Depends,status,Request
from fastapi.responses import JSONResponse
from helpers.config import get_setting,Settings
from controllers import DataController,ProjectController,ProcessController
import os
import aiofiles
from models import ResponseSignal
from .schema.ProcessModel import ProcessModel
from models.ProjectModel import ProjctModel
from models.chunkModel import ChunkModel
from models.db_schema import DataChunk

data_route = APIRouter(
    prefix='/api/v1/data'
)


@data_route.post('/upload/{project_id}')
async def upload_file(request:Request,project_id:str,file:UploadFile,setting: Settings= Depends(get_setting)):
    
    project_model = ProjctModel(db_client=request.app.db_client)
    
    project = await project_model.get_project_or_create_one(
        project_id=project_id
    )

    is_valid,signal = DataController().validation_upload_file(file=file)
    
    

    if not is_valid:
        return JSONResponse(
            content={
                'signal':signal
            },status_code=status.HTTP_400_BAD_REQUEST)
    
    
    project_path = ProjectController().get_project_path(project_id=project_id)

    file_path = DataController().genrate_unique_filename(origin_file_name=file.filename,project_id=project_id)
    
    try:

        async with aiofiles.open(file_path,'wb') as f:
        
            while chunc := await file.read(setting.DEFUALT_CHUNK_SIZE):
        
                await f.write(chunc)

    except Exception as e:
        
        return JSONResponse(content={
        
            'signal':ResponseSignal.FILE_UPLOAD_FAIELD.value
        
        },status_code=status.HTTP_400_BAD_REQUEST)
    
    return JSONResponse({
    
        'signal':ResponseSignal.FILE_UPLOAD_SUCCESS.value,
        'file':file_path,
        # 'project_id':str(project.id)
   
    })
    # return is_valid


@data_route.post('/process/{project_id}')
async def process_file(request:Request,project_id:str,process_data:ProcessModel):
    file_id = process_data.file_id 
    # return file_id
    project_model = ProjctModel(db_client=request.app.db_client)
    
    chunk_model = ChunkModel(db_client=request.app.db_client)

    project = await project_model.get_project_or_create_one(
        project_id=project_id
    )
    process = ProcessController(project_id=project_id)
    content = process.get_content(file_id=file_id)

    chunks = process.process_file_content(file_content=content,chunck=process_data.chanck_size,ovelap=process_data.overlab_size,)
    if chunks == None or len(chunks) == 0:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,content={
            'signal':ResponseSignal.PROCEESS_FIELD.value
        })
    # return chunks
    file_chunks_record = [
        DataChunk(
            chunk_text = val.page_content,
            chunk_metadata= val.metadata,
            chunk_order=i+1,
            chunk_project_id=project.id ,
        )
        for i,val in enumerate(chunks)
    ]

    count = await chunk_model.multi_insert_chunk(chunks=file_chunks_record)

    return JSONResponse({'message':f'successfully add {count}'})