from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    debts = relationship("Debt", back_populates="owner")
    settings = relationship("UserSettings", back_populates="user", uselist=False)

class Debt(Base):
    __tablename__ = 'debts'
    
    id = Column(Integer, primary_key=True, index=True)
    debt_type = Column(String, nullable=False)
    person_name = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String, default='UZS')
    description = Column(String, nullable=True)
    date_incurred = Column(DateTime, nullable=False)
    date_due = Column(DateTime, nullable=True)
    is_fully_paid = Column(Boolean, default=False)
    user_id = Column(Integer, ForeignKey('users.id'))
    owner = relationship("User", back_populates="debts")

class UserSettings(Base):
    __tablename__ = 'settings'
    
    id = Column(Integer, primary_key=True)
    default_currency = Column(String, default='UZS')
    reminder_time = Column(Integer, default=24)  
    user = relationship("User", back_populates="settings")
    user_id = Column(Integer, ForeignKey('users.id'))