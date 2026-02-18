from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class Settings(BaseModel):
    authjwt_secret_key: str = '5e8f1c9ad3802c968be0b5f3630f42ecdb741dd182ab2289976bdbb8d352337c'

class DebtBase(BaseModel):
    debt_type: str
    person_name: str
    amount: float
    currency: Optional[str] = 'UZS'
    description: Optional[str] = None
    date_incurred: datetime
    date_due: Optional[datetime] = None

class DebtCreate(DebtBase):
    pass

class DebtResponse(DebtBase):
    id: int
    is_fully_paid: bool
    model_config = ConfigDict(from_attributes=True)

class MonitoringResponse(BaseModel):
    total_owed_to : float
    total_owed_by : float
    current_balance : float

class SettingsUpdate(BaseModel):
    default_currency: str = "UZS"
    reminder_time: int = 24  

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "default_currency": "USD",
                "reminder_time": 12
            }
        }
    )

class SignUpModel(BaseModel):
    username: str
    email: str
    password: str

class LoginModel(BaseModel):
    username_or_email: str
    password: str