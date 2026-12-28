from pydantic import BaseModel

class userSchema(BaseModel):
    name: str
    designation: str

class registerSchema(BaseModel):
    name: str
    username: str
    email: str
    hash_password: str

class loginSchema(BaseModel):
    email: str
    password: str 

class authSchema(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str