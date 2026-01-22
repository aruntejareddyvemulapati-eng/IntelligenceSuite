"""Postman configuration settings."""

from pydantic_settings import BaseSettings
from typing import Optional


class PostmanConfig(BaseSettings):
    """Postman API configuration."""
    
    api_key: str = "simulated_postman_api_key_PMAK-abcdef123456"
    workspace_id: str = "simulated_workspace_id_12345"
    
    # API endpoints
    base_url: str = "https://api.postman.com"
    collections_endpoint: str = "/collections"
    environments_endpoint: str = "/environments"
    workspaces_endpoint: str = "/workspaces"
    
    # Request settings
    timeout: int = 30
    max_retries: int = 3
    
    # Simulation mode
    use_simulated_responses: bool = True
    simulation_delay_ms: int = 100
    
    class Config:
        env_prefix = "POSTMAN_"
        case_sensitive = False


# Singleton instance
postman_config = PostmanConfig()
