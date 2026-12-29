from passlib.context import CryptContext
from psycopg import Connection
from typing import Annotated
from fastapi import Depends
from .database import get_conn

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def hash_password(password : str):
    return pwd_context.hash(password)

def verify(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

DB = Annotated[Connection, Depends(get_conn, scope="function")]


