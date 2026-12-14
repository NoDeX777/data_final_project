import os
import bcrypt
from dotenv import load_dotenv
from libsql_client import create_client

load_dotenv()
DATABASE_URL = os.getenv("TURSO_URL")
AUTH_TOKEN = os.getenv("TURSO_TOKEN")
client = create_client(DATABASE_URL, auth_token=AUTH_TOKEN)