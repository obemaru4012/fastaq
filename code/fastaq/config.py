# type: ignore
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_env: str = "local"
    # Database
    engine: str = "mysql+pymysql"
    database_user: str = "fastaq"
    database_password: str = "fastaq"
    database_host: str = "fastaq-database"
    database_name: str = "fastaq_database"
    charset: str = "utf8mb4"
    # Vite
    vite_port: int = 5173
    # Other
    tz: str = "Asia/Tokyo"

    @property
    def is_dev(self) -> bool:
        return self.app_env in ("local", "develop")

    @property
    def vite_dev_server(self) -> str:
        return f"http://localhost:{self.vite_port}"

    @property
    def database_url(self) -> str:
        return (
            f"{self.engine}://{self.database_user}:{self.database_password}"
            f"@{self.database_host}/{self.database_name}?charset={self.charset}"
        )


settings = Settings()
