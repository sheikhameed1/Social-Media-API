from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from ..schemas import Token
from ..utils import DB, verify
from ..oauth2 import create_access_token

router = APIRouter(tags=["Authentication"])

@router.post("/login", response_model=Token)
def login( conn : DB, user_credentials : OAuth2PasswordRequestForm = Depends()):

    user = conn.execute("SELECT * FROM users where email= %s",(user_credentials.username,)).fetchone()
    if user is None:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid credentials")

    if not verify(user_credentials.password, user["password"]):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid credentials")

    access_token = create_access_token(data= {"user_id" : user["id"]})

    return {"access_token" : access_token, "token_type" : "bearer"}