from pydantic_settings import BaseSettings
from archipy.configs.base_config import BaseConfig

class Settings(BaseSettings):
    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

    HOST: str
    PORT: int

    KAFKA_BOOTSTRAP_SERVERS: str
    KAFKA_CONSUMER_GROUP: str

    POSTGRES_SQLALCHEMY__HOST: str
    POSTGRES_SQLALCHEMY__PORT: int
    POSTGRES_SQLALCHEMY__USERNAME: str
    POSTGRES_SQLALCHEMY__PASSWORD: str
    POSTGRES_SQLALCHEMY__DATABASE: str

    sender_email: str
    smtp_host: str
    smtp_port: int
    smtp_username: str
    smtp_password: str


settings = Settings()


class AppConfig(BaseConfig):
    # Optional: add your own fields; POSTGRES_SQLALCHEMY comes from BaseConfig
    # and is filled from env POSTGRES_SQLALCHEMY__HOST, __PORT, etc.
    pass

# Build the instance (reads from .env / env with __ delimiter)
config = AppConfig()
BaseConfig.set_global(config)