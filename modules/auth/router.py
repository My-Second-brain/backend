from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from database.connection import get_db
from modules.auth.schema import signUp
from modules.auth.service import create_user


auth_router = APIRouter(prefix="/auth")

@auth_router.post("/signup")
async def signup(user: signUp,db: Session = Depends(get_db)):
    new_user = create_user(db, user)

    if not new_user:
        return {"message": "User already exists"}
    
    return {"message": "Account created successfully"}

@auth_router.post("/login")
async def login():
    pass

