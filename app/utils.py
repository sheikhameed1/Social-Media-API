from passlib.context import CryptContext
import psycopg
from psycopg.rows import dict_row
import os
from dotenv import load_dotenv

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def hash_password(password : str):
    return pwd_context.hash(password)

def verify(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


load_dotenv()
DB_URL = os.getenv("DB_URL")
def get_conn():
    return psycopg.connect(DB_URL, row_factory= dict_row)
