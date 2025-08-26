from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_server: str
    database_name: str
    database_user: str
    database_password: str
    database_driver: str = "ODBC+Driver+17+for+SQL+Server"
    update_interval_days: int = 1

    @property
    def database_url(self) -> str:
        return f"mssql+pyodbc://{self.database_user}:{self.database_password}@{self.database_server}/{self.database_name}?driver={self.database_driver}"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8"
    }

settings = Settings()
