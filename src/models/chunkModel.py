from .BaseDataModel import BaseDataModel
from .enums.DataBaseEnum import DataBaseEnum
from .db_schema.data_chunk import DataChunk
from bson.objectid import ObjectId
from pymongo import InsertOne
class ChunkModel(BaseDataModel):
    def __init__(self, db_client):
        super().__init__(db_client)
        self.collection = self.db_client[DataBaseEnum.COLLECTION_POJECT_NAME.value]

    async def create_chunk(self,chunk: DataChunk):
        result = self.collection.insert_one(chunk.model_dump())
        chunk.id = result.inserted_id
        return chunk
    
    async def get_chunk(self,chunk_id:str):
        result = await self.collection.find_one({
            'id': ObjectId(chunk_id)
        })

        if result is None:
            return None
        
        print(result)
        
        return DataChunk(**result)
    
    async def multi_insert_chunk(self,chunks:list,batch_size = 100):
        for i in range(0,len(chunks),batch_size):
            batchs = chunks[i:i+batch_size]

            inserts = [
                InsertOne(val)
                for val in batchs
            ]

            self.collection.bulk_write(inserts)

        return len(chunks)
