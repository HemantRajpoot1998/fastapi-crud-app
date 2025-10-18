from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class BookBase(BaseModel):
    title: str
    description: Optional[str] = None

   

class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None


class BookOut(BookBase):
    id: int
    created_at: datetime


class Config:
    orm_mode = True