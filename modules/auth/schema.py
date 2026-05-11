class signUp(BaseModel):
    fullName: str
    email: str
    hashed_password: str


class logIn(BaseModel):
    email: str
    password: str
