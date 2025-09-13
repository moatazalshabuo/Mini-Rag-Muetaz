from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignal
class DataController(BaseController):
    
    def __init__(self):
        super().__init__()

    def validate_file_upload(self,file:UploadFile):

        if file.content_type not in self.settings.FILE_ALLOWED_TYPES:

            return False,ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value
        
        if file.size > (self.settings.FILE_MAX_SIZE * self.convertSize):

            return False,ResponseSignal.FILE_SIZE_EXCEEDED.value
        
        return True,ResponseSignal.FILE_UPLOAD_SUCCESS.value
