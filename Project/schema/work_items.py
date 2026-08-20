from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class WorkItemBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: str
    priority: str
    assignee_id: Optional[int] = None
    due_date: Optional[datetime] = None

class WorkItemCreate(WorkItemBase):
    pass 

class WorkItemUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None # mieeu ta
    status: Optional[str] = None
    priority: Optional[str] = None # uu tien
    assignee_id: Optional[int] = None # nguoi chuyen nhuong
    due_date: Optional[datetime] = None # han

class WorkItemResponse(WorkItemBase):
    id: int
    site_id: int
    created_at: datetime

    model_config = {
        "from_attributes" : True
    }