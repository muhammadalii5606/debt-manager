from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
import models 
from database import engine, Base
from api.debts import debt_router
from api.settings import settings_router
from api.monitoring import monitoring_router
from auth import auth_router
from fastapi_jwt_auth2 import AuthJWT
from schemas import Settings
app = FastAPI(
    title="Debt Manager API",
    description="Qarzlar va moliya monitoringi tizimi",
    version="1.0.0"
)
Base.metadata.create_all(bind=engine)
@AuthJWT.load_config
def get_config():
    return Settings()
app.include_router(auth_router)
app.include_router(debt_router)
app.include_router(settings_router)
app.include_router(monitoring_router)
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title="Debt Manager API",
        version="1.0.0",
        description="JWT orqali himoyalangan qarzlar monitoringi API",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }
    openapi_schema["security"] = [{"BearerAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema
app.openapi = custom_openapi

@app.get("/", tags=["Root"])
async def homepage():
    return {"message": "Welcome to the Debt Manager API"}