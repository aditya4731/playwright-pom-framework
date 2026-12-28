"""Central configuration, loaded from environment / .env (see .env.example)."""
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
USERNAME = os.getenv("SAUCE_USER", "standard_user")
PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")
LOCKED_USER = os.getenv("LOCKED_USER", "locked_out_user")