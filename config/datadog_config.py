"""DataDog configuration settings."""

from pydantic_settings import BaseSettings
from typing import Optional


class DataDogConfig(BaseSettings):
    """DataDog API configuration."""
    
    api_key: str = "simulated_datadog_api_key_123456789abcdef"
    app_key: str = "simulated_datadog_app_key_987654321fedcba"
    site: str = "datadoghq.com"
    
    # API endpoints
    base_url: str = "https://api.datadoghq.com"
    metrics_endpoint: str = "/api/v1/metrics"
    logs_endpoint: str = "/api/v2/logs"
    events_endpoint: str = "/api/v1/events"
    monitors_endpoint: str = "/api/v1/monitor"
    
    # Query settings
    default_time_range: int = 3600  # 1 hour in seconds
    max_results: int = 100
    
    # Simulation mode
    use_simulated_responses: bool = True
    simulation_delay_ms: int = 100
    
    class Config:
        env_prefix = "DATADOG_"
        case_sensitive = False


# Singleton instance
datadog_config = DataDogConfig()
