from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash
from .config import settings
password_hash=PasswordHash.recommended()
def hash_password(password:str)->str: return password_hash.hash(password)
def verify_password(password:str, hashed:str)->bool: return password_hash.verify(password,hashed)
def create_token(subject:str)->str:
    exp=datetime.now(timezone.utc)+timedelta(minutes=settings.jwt_expire_minutes)
    return jwt.encode({"sub":subject,"exp":exp},settings.jwt_secret,algorithm="HS256")
def decode_token(token:str)->str:
    payload=jwt.decode(token,settings.jwt_secret,algorithms=["HS256"])
    sub=payload.get("sub")
    if not sub: raise ValueError("token subject is missing")
    return str(sub)
