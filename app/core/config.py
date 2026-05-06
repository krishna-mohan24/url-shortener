from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str
    redis_url: str
    base_url: str = "http://localhost:8000"

    # how long to cache a redirect in Redis (seconds)
    cache_ttl: int = 3600

@lru_cache()
def get_settings() -> Settings:
    # lru_cache = singleton — same idea as @Bean in Spring
    return Settings()
