from typing import Annotated
from fastapi import APIRouter, Depends, Request
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from user.userSchema import userSchema, registerSchema, loginSchema, authSchema, Token
from user.controller import create_user_task, register_user, login_user, is_authenticated, Oauth_user, current_user
from db import get_db

task_route = APIRouter(prefix="/user")

@task_route.post("/create_user")
def test_api(body:userSchema, db: Session=Depends(get_db)):
    return create_user_task(body, db)


@task_route.post("/register")
def register_api(body: registerSchema, db: Session=Depends(get_db)):
    return register_user(body, db)

@task_route.post("/login")
def login_api(body: loginSchema, db: Session=Depends(get_db)):
    return login_user(body, db)

@task_route.get("/is_auth")
def auth_api(request: Request, db: Session=Depends(get_db)):
    return is_authenticated(request, db)

@task_route.post("/Oauth_login")
def Oauth_api(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Session=Depends(get_db)):
    return Oauth_user(form_data=form_data, db=db)

@task_route.get("/profile")
def current_user_api(current_me: Annotated[registerModel, Depends(current_user)]):
    return current_me
