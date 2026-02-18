from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, case
from database import get_db
from models import Debt, User
from fastapi_jwt_auth2 import AuthJWT

monitoring_router = APIRouter(prefix="/api/monitoring")

@monitoring_router.get("/")
async def get_monitoring(db: Session = Depends(get_db), Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    current_user = Authorize.get_jwt_subject()
    
    user = db.query(User).filter(User.username == current_user).first()
    results = db.query(
        func.sum(case((Debt.debt_type == 'owed_to', Debt.amount), else_=0)).label("to_me"),
        func.sum(case((Debt.debt_type == 'owed_by', Debt.amount), else_=0)).label("by_me")
    ).filter(Debt.user_id == user.id).first()

    total_to = results.to_me or 0
    total_by = results.by_me or 0

    return {
        "total_owed_to": total_to,
        "total_owed_by": total_by,
        "current_balance": total_to - total_by
    }