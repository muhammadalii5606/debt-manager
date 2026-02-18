from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models import UserSettings, User
from schemas import SettingsUpdate
from fastapi_jwt_auth2 import AuthJWT

settings_router = APIRouter(prefix="/api/settings")

@settings_router.get("/")
async def get_settings(db: Session = Depends(get_db), Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    current_user = Authorize.get_jwt_subject()
    user = db.query(User).filter(User.username == current_user).first()
    
    if not user.settings:
        new_settings = UserSettings(user_id=user.id)
        db.add(new_settings)
        db.commit()
        db.refresh(new_settings)
        return new_settings
    
    return user.settings

@settings_router.put("/", status_code=status.HTTP_200_OK)
async def update_settings(settings_data: SettingsUpdate, db: Session = Depends(get_db), Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    current_user = Authorize.get_jwt_subject()
    user = db.query(User).filter(User.username == current_user).first()
    
    settings = user.settings
    settings.default_currency = settings_data.default_currency
    settings.reminder_time = settings_data.reminder_time

    db.commit()
    db.refresh(settings)
    return {'message': 'Settings updated successfully', 'data': settings}