from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from .db import get_db
from .models import User
from .security import decode_token
oauth2=OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")
def current_user(token:str=Depends(oauth2), db:Session=Depends(get_db)):
    try: user_id=int(decode_token(token))
    except Exception: raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail={"code":"invalid_token","message":"Invalid or expired token"})
    user=db.get(User,user_id)
    if not user or not user.is_active: raise HTTPException(status_code=401,detail={"code":"user_not_found","message":"User is inactive or missing"})
    return user
