from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class PostCreate(BaseModel):
    title : str = Field(max_length=50)
    content : str
    published : bool = True

class PostOut(PostCreate):
    id : int
    created_at : datetime

class PostUpdate(PostCreate):
    published : bool

class UserCreate(BaseModel):
    email : EmailStr
    password : str = Field(min_length=8, max_length=8)

class UserOut(BaseModel):
    id : int
    email : EmailStr
    created_at : datetime