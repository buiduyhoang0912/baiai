import bcrypt
import jwt
from datetime import datetime , timezone , timedelta
import os
from dotenv import load_dotenv

SECRET_KEY = os.getenv("SECRET_KEY" , "BuiDuyHoang")
ALGORITHM = os.getenv("ALGORITHM" , "HS256")

def handle_check_password(password : str , hash_password : str) -> bool :
    return bcrypt.checkpw(password.encode("utf-8") , hash_password.encode("utf-8"))

def handle_hash_password(password : str) -> str  :
    return bcrypt.hashpw(password.encode("utf-8") , bcrypt.gensalt(15)).decode("utf-8")

# tao token
def handle_create_access_tooken(user_id : int ,role_name : str ,username : str) -> str :
    now_time = datetime.now(timezone.utc) # thoi gian tu khi tao token
    # noi dung ghi tren ve 
    payload = {
        "sub" : str(user_id),
        "role_name" : role_name,
        "username" : username ,
        "iat" : now_time ,
        "exp" : now_time + timedelta(minutes=1000) # thời gian sẽ chết sao 1000 p
    }
    # đóng dấu đỏ , định danh
    token = jwt.encode(
        payload , 
        SECRET_KEY ,
        algorithm=ALGORITHM
    )
    return token

# tao ve gia han
def handle_create_refresh_token(user_id : int) -> str :
    now_time = datetime.now(timezone.utc)

    payload = {
        "sub" : str(user_id),
        "iat" : now_time,
        "exp" : now_time + timedelta(days=7)
    }

    token = jwt.encode(
        payload,
        SECRET_KEY ,
        algorithm=ALGORITHM
    )
    return token

