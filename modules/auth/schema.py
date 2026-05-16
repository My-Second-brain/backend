from pydantic import BaseModel

class signUp(BaseModel):
    fullName: str
    email: str
    password: str


class logIn(BaseModel):
    email: str
    password: str
