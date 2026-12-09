from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, EmailStr, Field
Status=Literal["todo","in_progress","done"]
class ErrorBody(BaseModel): code:str; message:str; request_id:str|None=None
class UserCreate(BaseModel): email: EmailStr; password: str=Field(min_length=8,max_length=128)
class UserOut(BaseModel): model_config=ConfigDict(from_attributes=True); id:int; email:EmailStr; is_active:bool; created_at:datetime
class Token(BaseModel): access_token:str; token_type:str="bearer"
class TaskCreate(BaseModel): title:str=Field(min_length=1,max_length=120); description:str|None=None; status:Status="todo"
class TaskUpdate(BaseModel): title:str|None=Field(default=None,min_length=1,max_length=120); description:str|None=None; status:Status|None=None
class TaskOut(BaseModel): model_config=ConfigDict(from_attributes=True); id:int; title:str; description:str|None; status:Status; owner_id:int; created_at:datetime; updated_at:datetime
