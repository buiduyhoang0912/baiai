# Thêm sửa xóa nhân viên trong 1 ông trình cụ thể
from pydantic import BaseModel
from datetime import datetime 

class MemberBase(BaseModel) :
    role : str

class MemberCreate(MemberBase) :
    user_id : int

class MemberReponse(BaseModel) :
    site_id : int
    user_id : int 
    joined_at : datetime

    model_config = {
        "from_attributes" : True
    }