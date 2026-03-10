from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from enum import Enum

class InteractionType(str, Enum):
    EMAIL = "email"
    CHAT = "chat"
    CALL = "call"
    MEETING = "meeting"
    NOTE = "note"

# Contact Schemas
class ContactBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    company: Optional[str] = None

class ContactCreate(ContactBase):
    pass

class ContactUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    company: Optional[str] = None

class Contact(ContactBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Interaction Schemas
class InteractionBase(BaseModel):
    contact_id: int
    interaction_type: InteractionType
    subject: str
    content: str

class InteractionCreate(InteractionBase):
    pass

class InteractionUpdate(BaseModel):
    subject: Optional[str] = None
    content: Optional[str] = None
    ai_summary: Optional[str] = None

class Interaction(InteractionBase):
    id: int
    ai_summary: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Agent Schemas
class AgentBase(BaseModel):
    name: str
    description: Optional[str] = None
    is_active: bool = True

class AgentCreate(AgentBase):
    pass

class AgentUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None

class Agent(AgentBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
