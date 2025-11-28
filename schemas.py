from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class SubscriberCreate(BaseModel):
    first_name: Optional[str]
    last_name: Optional[str]
    email: EmailStr
    username: str
    password: str

class SubscriberOut(BaseModel):
    id: int
    first_name: Optional[str]
    last_name: Optional[str]
    email: EmailStr
    username: str
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True

class SubscriberUpdate(BaseModel):
    first_name: Optional[str]
    last_name: Optional[str]
    email: Optional[EmailStr]
    username: Optional[str]
    password: Optional[str]
    is_active: Optional[bool]

class MailingCreate(BaseModel):
    subject: str
    body: str
    send_date: Optional[datetime] = None
    subscriber_ids: Optional[List[int]] = []

class MailingOut(BaseModel):
    id: int
    subject: str
    body: str
    send_date: Optional[datetime]
    created_at: datetime
    subscriber_ids: List[int] = []

    class Config:
        orm_mode = True
        from_attributes = True

class MailingUpdate(BaseModel):
    subject: Optional[str]
    body: Optional[str]
    send_date: Optional[datetime]