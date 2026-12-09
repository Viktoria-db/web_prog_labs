from fastapi import APIRouter, Depends, Form, Header, Response, status
from sqlalchemy.orm import Session
from .db import get_db
from .dependencies import current_user
from .models import User
from .schemas import TaskCreate,TaskOut,TaskUpdate,Token,UserCreate,UserOut
from .services import AuthService,TaskService
router=APIRouter(prefix="/api/v1")
@router.get("/health")
def health(): return {"status":"ok"}
@router.post("/auth/register",response_model=UserOut,status_code=201)
def register(data:UserCreate,db:Session=Depends(get_db)): return AuthService(db).register(data)
@router.post("/auth/login",response_model=Token)
def login(username:str=Form(),password:str=Form(),db:Session=Depends(get_db)): return Token(access_token=AuthService(db).login(username,password))
@router.get("/me",response_model=UserOut)
def me(user:User=Depends(current_user)): return user
@router.post("/tasks",response_model=TaskOut,status_code=201)
def create_task(data:TaskCreate,user=Depends(current_user),db:Session=Depends(get_db)): return TaskService(db).create(user,data)
@router.get("/tasks",response_model=list[TaskOut])
def list_tasks(user=Depends(current_user),db:Session=Depends(get_db)): return TaskService(db).list(user)
@router.patch("/tasks/{task_id}",response_model=TaskOut)
def update_task(task_id:int,data:TaskUpdate,user=Depends(current_user),db:Session=Depends(get_db)): return TaskService(db).update(user,task_id,data)
@router.delete("/tasks/{task_id}",status_code=204)
def delete_task(task_id:int,user=Depends(current_user),db:Session=Depends(get_db)): TaskService(db).delete(user,task_id); return Response(status_code=204)
