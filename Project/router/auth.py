from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session
from db.database import get_db
from schema import * 
from service import *


router = APIRouter(prefix="/auth", tags=["Authentication"])

# dki
@router.post("/register" , response_model=UserResponse , status_code=status.HTTP_201_CREATED)
def register(user_data : UserCreate , db : Session = Depends(get_db)) :
    new_user = register_user(user_data , db )
    return new_user 

@router.post("/login") 
def login(user_data : UserLogin , db : Session = Depends(get_db)) :
    token_data = authenticate_user(user_data , db )
    return token_data