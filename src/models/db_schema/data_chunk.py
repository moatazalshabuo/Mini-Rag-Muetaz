from pydantic import BaseModel,Field,field_validator
from typing import Optional
from bson.objectid import ObjectId

class DataChunk(BaseModel):
    id : Optional[ObjectId] = Field(None,alias='_id')
    chunk_text : str
    chunk_metadata: dict
    chunk_order: int = Field(...,gt=0)
    chunk_project_id : Optional[ObjectId]

 
    
    class Config:
        arbitrary_types_allowed = True
        arbitrary_types_allowed = True