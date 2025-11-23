from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignal
from .ProjectController import ProjectController
import re
import os



class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.convet_byte_to_mg = 1048576 


    def validation_upload_file(self,file:UploadFile):
        if file.content_type not in self.app_setting.FILE_ALLWOED_TYPE:
            return False,ResponseSignal.FILE_VALIDATED_SUCCESS
        if file.size > self.app_setting.FILE_SIZE * self.convet_byte_to_mg:
            return False,ResponseSignal.FILE_SIZE_EXCEEDED
        return True,ResponseSignal.FILE_UPLOAD_SUCCESS.value
    
    def genrate_unique_filename(self,origin_file_name:str, project_id:str):
        random_file_name = self.genrate_random_string()

        project_dir = ProjectController().get_project_path(project_id=project_id)

        cleaned_file_name = self.get_clean_file_name(origin_file_name=origin_file_name)

        new_file_name = os.path.join(project_dir,random_file_name +'_'+cleaned_file_name)

        while os.path.exists(new_file_name):
             
             random_file_name = self.genrate_random_string()
             
             new_file_name = os.path.join(project_dir,random_file_name +'_'+cleaned_file_name)

        return new_file_name

    def get_clean_file_name(self,origin_file_name:str):
        cleaned_name = re.sub(r'[^\w.]','',origin_file_name.strip())

        cleaned_name = cleaned_name.replace(' ','_')

        return cleaned_name