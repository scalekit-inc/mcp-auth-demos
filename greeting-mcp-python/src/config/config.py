"""
Configuration management for the Python MCP Server.

This module handles all environment variables and server configuration,
including Scalekit authentication settings and MCP server parameters.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Server configuration class with environment variable defaults."""
    
    # Server identification
    SERVER_NAME = "Python MCP Server"
    SERVER_VERSION = "1.0.0"
    
    # Server settings
    PORT = int(os.getenv("PORT", 3003))  # Default port for MCP server
    LOG_LEVEL = os.getenv("LOG_LEVEL", "info")  # Logging level (debug, info, warning, error)
    
    # Scalekit OAuth 2.1 configuration
    SCALEKIT_ENVIRONMENT_URL = os.getenv("SCALEKIT_ENVIRONMENT_URL", "")  # Scalekit environment URL
    SCALEKIT_CLIENT_ID = os.getenv("SCALEKIT_CLIENT_ID", "")  # Scalekit client ID
    SCALEKIT_CLIENT_SECRET = os.getenv("SCALEKIT_CLIENT_SECRET", "")  # Scalekit client secret
    
    # MCP server configuration
    MCP_SERVER_ID = os.getenv("MCP_SERVER_ID", "")  # Unique MCP server identifier
    
    # OAuth 2.1 protected resource metadata (optional - will use defaults if not provided)
    PROTECTED_RESOURCE_METADATA = os.getenv("PROTECTED_RESOURCE_METADATA", "")

    EXPECTED_AUDIENCE = os.getenv("EXPECTED_AUDIENCE", "")  # Expected audience for token validation

# Global configuration instance
config = Config()
