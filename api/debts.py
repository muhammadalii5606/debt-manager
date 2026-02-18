from fastapi import APIRouter, Depends, status, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, case
from database import get_db
from models import Debt, User
from schemas import DebtCreate, DebtResponse
from fastapi_jwt_auth2 import AuthJWT
from fastapi.encoders import jsonable_encoder

debt_router = APIRouter(prefix="/api/debts")

@debt_router.get("/")
async def get_debts(
    debt_type: str = Query(None), 
    db: Session = Depends(get_db), 
    Authorize: AuthJWT = Depends()
):
    Authorize.jwt_required()
    current_user = Authorize.get_jwt_subject()
    user = db.query(User).filter(User.username == current_user).first()

    if debt_type == "individual":
        results = db.query(
            Debt.person_name,
            func.sum(case((Debt.debt_type == "owed_to", Debt.amount), else_=0)).label("to_me"),
            func.sum(case((Debt.debt_type == "owed_by", Debt.amount), else_=0)).label("by_me")
        ).filter(Debt.user_id == user.id).group_by(Debt.person_name).all()
        
        data = []
        for res in results:
            data.append({
                "name": res.person_name,
                "to_me": res.to_me,
                "by_me": res.by_me,
                "balance": res.to_me - res.by_me
            })
        return data

    query = db.query(Debt).filter(Debt.user_id == user.id)
    if debt_type:
        query = query.filter(Debt.debt_type == debt_type)
    
    return jsonable_encoder(query.all())

@debt_router.post("/", status_code=status.HTTP_201_CREATED)
async def add_debt(debt: DebtCreate, db: Session = Depends(get_db), Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    current_user = Authorize.get_jwt_subject()
    user = db.query(User).filter(User.username == current_user).first()

    new_debt = Debt(**debt.model_dump(), user_id=user.id)
    db.add(new_debt)
    db.commit()
    db.refresh(new_debt)
    return new_debt