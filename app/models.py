from pydantic import BaseModel
from typing import Optional


class TaskCreate(BaseModel):
    title: str
    done: bool = False


class TaskUpdate(BaseModel):
    done: bool


class Task(BaseModel):
    id: int
    title: str
    done: bool
