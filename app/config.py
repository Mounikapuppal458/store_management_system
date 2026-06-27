"""
App configuration.
Uses SQLite for simplicity (no separate DB server needed to run this project).
"""

import os

# SQLite database file - will be created automatically in project root
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./store.db")

# Secret key for JWT signing - in production, load this from an environment variable
SECRET_KEY = os.getenv("SECRET_KEY", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJtb3VuaWthIiwicm9sZSI6ImN1c3RvbWVyIiwiZXhwIjoxNzgyNTAzNDI4fQ.SlCuVHdqLwTeGgWTNuMkIurcMtGKlpMP3pkfWG-tUHs")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60
