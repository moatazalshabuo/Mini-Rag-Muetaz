from pydantic import BaseModel

class ProcessModel(BaseModel):
    file_id : str
    chanck_size: int = 100 
    overlab_size :int = 20 
    do_reset: int = 0