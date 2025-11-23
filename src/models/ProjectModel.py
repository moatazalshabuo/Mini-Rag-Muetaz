from .BaseDataModel import BaseDataModel
from .enums.DataBaseEnum import DataBaseEnum
from .db_schema.project import Project

class ProjctModel(BaseDataModel):
    def __init__(self, db_client):
        super().__init__(db_client)
        self.collection = self.db_client[DataBaseEnum.COLLECTION_POJECT_NAME.value]

    async def create_project(self,project:Project):
        result = await self.collection.insert_one(project.model_dump())
        project._id = result.inserted_id

        return project
    
    async def get_project_or_create_one(self,project_id:str):

        record = await self.collection.find_one({
            'project_id':project_id
        })
        # print(record)
        if record is None:
            project = Project(project_id=project_id)
            project = await self.create_project(project=project)

            return project
        
        return Project(**record)
    
    async def get_all_projects(self, page: int=1, page_size:int = 10):
        
        total_documints = await self.collection.count_documents({})

        pages = total_documints // page_size

        if total_documints % page_size > 0:
            pages += 1

        cursor = self.collection.find().skip((page-1) * page_size).limit(page_size)

        projects = []

        async for documnet in cursor:
            projects.append(
                documnet
            )
        return projects,pages
        