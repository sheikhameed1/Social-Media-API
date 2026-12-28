from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class PostCreate(BaseModel):
    title : str = Field(max_length=50)
    content : str
    published : bool = True

class PostOut(PostCreate):
    id : int
    created_at : datetime
    user_id : int
    votes : int

class PostUpdate(PostCreate):
    published : bool

class UserCreate(BaseModel):
    email : EmailStr
    password : str = Field(min_length=8, max_length=8)

class UserOut(BaseModel):
    id : int
    email : EmailStr
    created_at : datetime

class Token(BaseModel):
    access_token : str
    token_type : str

class TokenData(BaseModel):
    id : int

class Vote(BaseModel):
    post_id : int
    dir : int = Field(ge=0, le=1)