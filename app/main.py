from fastapi import FastAPI

from app.config import settings
from app.db import Base, engine
from app.routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)

app.include_router(router)