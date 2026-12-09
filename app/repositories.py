from sqlalchemy import select
from sqlalchemy.orm import Session
from .models import Task, User
class UserRepository:
    def __init__(self,db:Session): self.db=db
    def by_email(self,email): return self.db.scalar(select(User).where(User.email==email))
    def by_id(self,user_id): return self.db.get(User,user_id)
    def add(self,user): self.db.add(user); self.db.flush(); return user
class TaskRepository:
    def __init__(self,db:Session): self.db=db
    def list_for_owner(self,owner_id): return list(self.db.scalars(select(Task).where(Task.owner_id==owner_id).order_by(Task.id.desc())))
    def get_for_owner(self,task_id,owner_id): return self.db.scalar(select(Task).where(Task.id==task_id,Task.owner_id==owner_id))
