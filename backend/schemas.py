from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from models import InteractionType, SentimentType

class HCPBase(BaseModel):
    name: str
    specialty: Optional[str] = None
    hospital: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

class HCPCreate(HCPBase):
    pass

class HCPResponse(HCPBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class InteractionBase(BaseModel):
    hcp_id: int
    interaction_type: InteractionType
    date: datetime
    time: Optional[str] = None
    attendees: Optional[str] = None
    topics_discussed: Optional[str] = None
    materials_shared: Optional[str] = None
    samples_distributed: Optional[str] = None
    sentiment: Optional[SentimentType] = SentimentType.NEUTRAL
    outcomes: Optional[str] = None
    follow_up_actions: Optional[str] = None
    voice_note_summary: Optional[str] = None

class InteractionCreate(InteractionBase):
    pass

class InteractionUpdate(BaseModel):
    interaction_type: Optional[InteractionType] = None
    date: Optional[datetime] = None
    time: Optional[str] = None
    attendees: Optional[str] = None
    topics_discussed: Optional[str] = None
    materials_shared: Optional[str] = None
    samples_distributed: Optional[str] = None
    sentiment: Optional[SentimentType] = None
    outcomes: Optional[str] = None
    follow_up_actions: Optional[str] = None
    voice_note_summary: Optional[str] = None

class InteractionResponse(InteractionBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class ChatMessage(BaseModel):
    message: str
    hcp_id: Optional[int] = None

class ChatResponse(BaseModel):
    response: str
    action_taken: Optional[str] = None
    interaction_id: Optional[int] = None
