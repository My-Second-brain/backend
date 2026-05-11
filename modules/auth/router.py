from fastapi import APIRouter


auth_router = APIRouter(prefix="/auth")

@auth_router.post("/signup")
async def signup():
    pass

@auth_router.post("/login")
async def login():
    pass

