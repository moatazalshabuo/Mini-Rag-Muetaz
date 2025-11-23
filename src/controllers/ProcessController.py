from .BaseController import BaseController
from .ProjectController import ProjectController
import os
from langchain_community.document_loaders import TextLoader 
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from models import FileType

class ProcessController(BaseController):

    def __init__(self,project_id:str):
        super().__init__()
        self.project_id = project_id
        self.project_path = ProjectController().get_project_path(project_id=project_id)

    def get_file_extintion(self,file_id:str):
        return os.path.splitext(file_id)[-1]
    
    def get_loader(self,file_id:str):
        # print(file_id)
        ext = self.get_file_extintion(file_id=str(file_id))

        file_path = os.path.join(self.project_path,file_id)
        if ext == FileType.TXT.value:
            return TextLoader(file_path,encoding='utf-8')
        elif ext == FileType.PDF.value:
            return PyMuPDFLoader(file_path)
        else:
            None

    def get_content(self,file_id):

        load = self.get_loader(file_id=file_id).load()

        return load
    
    def process_file_content(self,file_content:list,chunck:int = 100,ovelap:int=20):

        textSpleter = RecursiveCharacterTextSplitter(
            chunk_size=chunck,
            chunk_overlap=ovelap,
            length_function=len
        )

        file_text = [ rec.page_content
            for rec in file_content
        ]

        file_metadats = [ rec.metadata
            for rec in file_content
        ]
        # print(file_metadats)
        chuncks = textSpleter.create_documents(
            file_text,metadatas=file_metadats
        )

        return chuncks