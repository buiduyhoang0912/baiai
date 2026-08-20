from fastapi import HTTPException , status
from sqlalchemy.orm import Session
from models import *
from schema import * 
from core import * 

def register_user(user_data : UserCreate , db : Session) :
    check_email = db.query(UserModel).filter(UserModel.email == user_data.email).first()
    if check_email : 
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST ,
            detail="Email nay da ton tai"
        )

    hashed_pass = handle_hash_password(user_data.password)
    new_user = UserModel(
        email = user_data.email ,
        password_hash = hashed_pass ,
        full_name = user_data.fullname ,
        role = user_data.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def authenticate_user(user_data : UserLogin , db : Session) :
    user = db.query(UserModel).filter(UserModel.email == user_data.email).first()

    if not user or not handle_check_password(user_data.password, user.password_hash):
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED ,
            detail="Email hoac mat khau khong dung"
        )

    if not user.is_active :
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tai khoan nay da bi khoa"
        )

    access_token = handle_create_access_tooken(user.id , user.role , user.full_name)
    refresh_token = handle_create_refresh_token(user.id)

    return {
        "access_token" : access_token ,
        "refresh_token" : refresh_token ,
        "token_type" : "bearer"
    }