# from pydantic import BaseSettings

# class Settings(BaseSettings):
#     database_hostname: str
#     database_port: str
#     database_username: str
#     database_password: str
#     database_name: str
#     secret_key: str
#     algorithm: str
#     access_token_expire_minutes: int

#     class Config:
#         env_file = ".env"


# settings = Settings()
from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_hostname: str = Field(..., env="DATABASE_HOSTNAME")
    database_port: str = Field(..., env="DATABASE_PORT")
    database_username: str = Field(..., env="DATABASE_USERNAME")
    database_password: str = Field(..., env="DATABASE_PASSWORD")
    database_name: str = Field(..., env="DATABASE_NAME")
    secret_key: str = Field(..., env="SECRET_KEY")
    algorithm: str = Field(..., env="ALGORITHM")
    access_token_expire_minutes: int = Field(..., env="ACCESS_TOKEN_EXPIRE_MINUTES")

    class Config:
        env_file = ".env"

settings = Settings()