from __future__ import annotations

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    service_name: str = "customer-service"
    environment: str = "local"


def load_settings() -> Settings:
    return Settings(
        service_name=os.getenv("SERVICE_NAME", "customer-service"),
        environment=os.getenv("ENVIRONMENT", "local"),
    )

