from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User, UserSettings
from schemas import SignUpModel, LoginModel
from fastapi_jwt_auth2 import AuthJWT
from werkzeug.security import generate_password_hash, check_password_hash

auth_router = APIRouter(prefix="/auth") 

@auth_router.post("/signup", status_code=status.HTTP_201_CREATED)
async def signup(user: SignUpModel, db: Session = Depends(get_db)):
    db_email = db.query(User).filter(User.email == user.email).first()
    if db_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email allaqachon mavjud")
    
    db_username = db.query(User).filter(User.username == user.username).first()
    if db_username:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username band")
    new_user = User(
        username=user.username,
        email=user.email,
        password=generate_password_hash(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    new_settings = UserSettings(user_id=new_user.id)
    db.add(new_settings)
    db.commit()

    return {"message": "Muvaffaqiyatli ro'yxatdan o'tdingiz"}

@auth_router.post("/login")
async def login(user: LoginModel, db: Session = Depends(get_db), Authorize: AuthJWT = Depends()):
    db_user = db.query(User).filter(
        (User.username == user.username_or_email) | (User.email == user.username_or_email)
    ).first()

    if db_user and check_password_hash(db_user.password, user.password):
        access_token = Authorize.create_access_token(subject=db_user.username)
        refresh_token = Authorize.create_refresh_token(subject=db_user.username)
        
        return {"access": access_token, "refresh": refresh_token}
    
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Username yoki parol xato")