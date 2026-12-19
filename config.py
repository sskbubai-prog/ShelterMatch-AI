from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    app_name: str = "ShelterMatch AI"

    app_env: str = "development"

    secret_key: str

    database_url: str = "sqlite:///./sheltermatch.db"

    token_expire_minutes: int = 480

    cors_origins: str = (
        "http://127.0.0.1:8000,http://localhost:8000"
    )

    occupancy_stale_hours: int = 12

    over_crowding_threshold: float = 0.90

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    @property
    def allowed_origins(self):
        return [
            origin.strip()
            for origin in self.cors_origins.split(",")
            if origin.strip()
        ]


settings = Settings()