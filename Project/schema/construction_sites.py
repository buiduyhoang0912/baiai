# Tạo hoặc sửa thông tin dự án

from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class SiteBase(BaseModel) :
    name : str
    description : Optional[str] = None

class SiteCreate(SiteBase) :
    pass

class SiteUpdate(BaseModel) :
    name : Optional[str] = None
    description : Optional[str] = None

class SiteResponse(SiteBase) :
    id : int 
    owner_id : int 
    created_at : datetime

    model_config = {
        "from_attributes" : True
    }