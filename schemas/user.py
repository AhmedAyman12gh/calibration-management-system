from pydantic import BaseModel


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"    
    role: str
    mustChange: bool
    
class UserCreate(BaseModel):
    username: str
    fullName: str
    password: str
    role: str    


class ChangePassword(BaseModel):
    old_password: str
    new_password: str    