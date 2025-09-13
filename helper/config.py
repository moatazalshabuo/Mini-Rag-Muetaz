from pydantic_settings import BaseSettings,SettingsConfigDict


class Setting(BaseSettings):
    APP_NAME :str
    APP_VERSION :str
    OPEN_AI_KEY :str
    
    FILE_ALLOWED_TYPES: list
    FILE_MAX_SIZE:int
    CHUNK_NUM: int
    class Config:
        env_file = '.env'

def get_settig():
    return Setting()