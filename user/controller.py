from typing import Annotated
from fastapi import HTTPException, status, Request, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from user.userModel import userModel, registerModel
from user.userSchema import userSchema, registerSchema, loginSchema, authSchema, Token
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
from settings import settings
from datetime import timedelta, datetime, timezone
from db import get_db


password_hash = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/user/Oauth_login")
def hash_password(password: str):
     return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def create_user_task(body:userSchema, db: Session) -> userModel:
   
    newUser = userModel(
        name = body.name,
        designation = body.designation
    )
    print("userSchema", body.model_dump(), newUser)
    db.add(newUser)
    db.commit()
    db.refresh(newUser)
    return newUser

#Register
def register_user(body: registerSchema, db: Session) -> registerModel:
    user = db.query(registerModel).filter(registerModel.username == body.username).first()
    if user:
        raise HTTPException(status_code= 400, detail="Username already exist")
    email = db.query(registerModel).filter(registerModel.email == body.email).first()
    if email:
        raise HTTPException(status_code = 400, detail="Email already exist")    
    pwd = hash_password(body.hash_password)
    register_user_val = registerModel(
        name = body.name,
        username = body.username,
        email = body.email,
        hash_password = pwd
    )
    db.add(register_user_val)
    db.commit()
    db.refresh(register_user_val)
    return register_user_val

def login_user(body: loginSchema, db: Session) -> registerModel:
    user = db.query(registerModel).filter(body.email == registerModel.email).first()
    if not user:
        raise HTTPException(status_code = 400, detail= "Invalid Email")
    if not verify_password(body.password, user.hash_password):
        raise HTTPException(status_code = 400, detail= "Invalid Password")
    exp_time = datetime.now() + timedelta(seconds = 50)
    token = jwt.encode({"_Id": user.id, "exp":exp_time.timestamp()}, 
    settings.SECRET, settings.ALGORITHM)
    # print("jwt", token)
    return token

def is_authenticated(request: Request, db: Session):
    try:
        auth_token = request.headers.get('authorization')

        if not auth_token:
            raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail="You Are Unauthorized")
        token = auth_token.split(' ')[-1]
        data = jwt.decode(token, settings.SECRET, settings.ALGORITHM)
        print("isAuth", data)
        userId = data['_Id']
        print("userId", userId)
        result = db.query(registerModel).filter(registerModel.id == userId).first()
        if not result:
            raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail= "You Are Unauthorized")
        return result
    except InvalidTokenError:
        raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail= "You Are Unauthorized")


def create_access_token(data: dict, expires_delta: timedelta):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta if expires_delta is not None else timedelta(minutes = 30))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET, algorithm=settings.ALGORITHM)
#OAuth User

def Oauth_user(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Annotated[Session, Depends(get_db)]) -> Token:
    print("OAuth", form_data)
    # return "OAuth"
    user = db.query(registerModel).filter(form_data.username == registerModel.username).first()
    if not user:
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail="Unauthorized User")
    if not verify_password(form_data.password, user.hash_password):
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail="Incorrect Password")
    access_token_expires = timedelta(minutes = 30)
    access_token = create_access_token(
        data={"sub": str(user.username)},
        expires_delta= access_token_expires
    )
    return Token(access_token= access_token, token_type="bearer")

def current_user(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[Session, Depends(get_db)]):
    credential_exception = HTTPException(
        status_code= status.HTTP_401_UNAUTHORIZED,
        detail= "Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )
    try:
        payload = jwt.decode(token, settings.SECRET, algorithms=[settings.ALGORITHM])
        print("payload", payload)
        username: str | None = payload.get("sub")
        if username is None:
            raise credential_exception
    except InvalidTokenError: 
        raise credential_exception
    user = db.query(registerModel).filter(registerModel.username == username).first()
    return user