import os

from dotenv import load_dotenv

load_dotenv()


class DataBase:
    DB_HOST = os.getenv('DB_HOST')
    DB_PORT = os.getenv('DB_PORT')
    DB_NAME = os.getenv('DB_NAME')
    DB_USER = os.getenv('DB_USER')
    DB_PASS = os.getenv('DB_PASS')

    USER = f"{DB_USER}:{DB_PASS}"
    DATABASE = f"{DB_HOST}:{DB_PORT}/{DB_NAME}"
    URL_DB = f"postgresql+asyncpg://{USER}@{DATABASE}"


class Config:
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    JWT_REFRESH_SECRET_KEY = os.getenv("JWT_REFRESH_SECRET_KEY")
    ALGORITHM = os.getenv("ALGORITHM")


class AuthJWT:
    ACCESS_TOKEN_EXPIRE_MINUTES = 15
    REFRESH_TOKEN_EXPIRE_DAYS = 3


class Settings:
    db: DataBase = DataBase()
    config: Config = Config()
    auth_jwt: AuthJWT = AuthJWT()


settings: Settings = Settings()
