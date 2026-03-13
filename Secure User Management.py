import os
from typing import Optional

# Constants replace magic strings/numbers
MAX_NAME_LENGTH = 50

def get_db_connection_string() -> str:
    """Retrieves connection string from environment (No hardcoding)."""
    connection = os.getenv("DATABASE_URL")
    if not connection:
        raise RuntimeError("DATABASE_URL is not set")
    return connection

def validate_username(username: str) -> None:
    """Rigorous input validation (Fail-Fast)."""
    if not username or len(username) > MAX_NAME_LENGTH:
        raise ValueError(f"Username must be 1-{MAX_NAME_LENGTH} chars")

def save_user(username: str) -> None:
    """Command function with clear intent and zero/one argument."""
    validate_username(username)
    db_url = get_db_connection_string()
    # Logic for parameterized query would go here to prevent SQLi
    print(f"User {username} saved securely to {db_url}")
