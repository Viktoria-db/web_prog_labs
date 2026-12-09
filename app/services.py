from fastapi import HTTPException
from sqlalchemy.orm import Session
from .models import Task, User
from .repositories import TaskRepository, UserRepository
from .schemas import TaskCreate, TaskUpdate, UserCreate
from .security import create_token, hash_password, verify_password
class AuthService:
    def __init__(self,db:Session): self.users=UserRepository(db); self.db=db
    def register(self,data:UserCreate):
        if self.users.by_email(data.email): raise HTTPException(409,{"code":"email_taken","message":"Email is already registered"})
        user=self.users.add(User(email=data.email,password_hash=hash_password(data.password)))
        self.db.commit(); self.db.refresh(user); return user
    def login(self,email,password):
        user=self.users.by_email(email)
        if not user or not verify_password(password,user.password_hash): raise HTTPException(401,{"code":"invalid_credentials","message":"Invalid email or password"})
        return create_token(str(user.id))
class TaskService:
    def __init__(self,db:Session): self.db=db; self.repo=TaskRepository(db)
    def create(self,user:User,data:TaskCreate):
        task=Task(owner_id=user.id,**data.model_dump()); self.db.add(task); self.db.commit(); self.db.refresh(task); return task
    def list(self,user): return self.repo.list_for_owner(user.id)
    def update(self,user,task_id,data:TaskUpdate):
        task=self.repo.get_for_owner(task_id,user.id)
        if not task: raise HTTPException(404,{"code":"task_not_found","message":"Task not found"})
        for k,v in data.model_dump(exclude_unset=True).items(): setattr(task,k,v)
        self.db.commit(); self.db.refresh(task); return task
    def delete(self,user,task_id):
        task=self.repo.get_for_owner(task_id,user.id)
        if not task: raise HTTPException(404,{"code":"task_not_found","message":"Task not found"})
        self.db.delete(task); self.db.commit()
