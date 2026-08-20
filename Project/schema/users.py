from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UserBase(BaseModel) :
    email : str
    fullname : str 
    role : Optional[str] = "User"
    is_active : Optional[bool] = True

# kế thừa thằng trên , thêm pass dùng cho dki
class UserCreate(UserBase) :
    password : str

class UserLogin(BaseModel) :
    email : str 
    password : str

# Kế thừa thằng trên , trả về cho clent chỉ hiện id k hiện pass
class UserResponse(BaseModel) :
    id : int 
    email : str
    full_name : str 
    role : Optional[str] = "User"
    is_active : Optional[bool] = True
    created_at : datetime

    model_config = {
        "from_attributes" : True
    }

