from pydantic import BaseModel
from typing import Optional, List

class GroupCreate(BaseModel):
    name: str
    team: Optional[str] = None
    sort_order: int = 0

class GroupOut(BaseModel):
    id: int
    name: str
    team: Optional[str] = None
    sort_order: int
    class Config:
        from_attributes = True

class TemplateCreate(BaseModel):
    title: str
    category: Optional[str] = None
    default_duration_days: int = 5
    color: str = "#999999"

class TemplateOut(BaseModel):
    id: int
    title: str
    category: Optional[str] = None
    default_duration_days: int
    color: str
    class Config:
        from_attributes = True

class ItemCreate(BaseModel):
    # Create from template OR custom
    title: Optional[str] = None
    template_id: Optional[int] = None
    group_id: int
    start_ts: int
    # Optional override
    end_ts: Optional[int] = None
    category: Optional[str] = None
    color: Optional[str] = None
    notes: Optional[str] = None

class ItemUpdate(BaseModel):
    title: Optional[str] = None
    group_id: Optional[int] = None
    start_ts: Optional[int] = None
    end_ts: Optional[int] = None
    category: Optional[str] = None
    color: Optional[str] = None
    notes: Optional[str] = None

class ItemOut(BaseModel):
    id: int
    title: str
    group_id: int
    start_ts: int
    end_ts: int
    category: Optional[str] = None
    color: str
    template_id: Optional[int] = None
    notes: Optional[str] = None
    class Config:
        from_attributes = True
