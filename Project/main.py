from fastapi import FastAPI
from db.database import engine , Base
from models import *
from router import *

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Construction Management API")

app.include_router(router)
app.include_router(router)

@app.get("/check")
def check():
    return {
        "message" : "He thong da hoat dong",
        "database" : "Da ket noi thanh cong"
    }
