import os
from typing import Annotated

from pydantic import field_validator

from pydantic_settings import BaseSettings, ForceDecode, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(enable_decoding=False)

    APP_NAME : str
    APP_VERSION : str
    OPEN_AI_KEY : str

    FILE_ALLWOED_TYPE : list[str]
    FILE_SIZE: int
    DEFUALT_CHUNK_SIZE:int
    MANGODB_URL : str
    MANGODB_DATABASE : str
    @field_validator('FILE_ALLWOED_TYPE', mode='before')
    @classmethod
    def decode_numbers1(cls, v: str) -> list[str]:
        return [str(x) for x in v.split(',')]
    
def get_setting():
    return Settings()