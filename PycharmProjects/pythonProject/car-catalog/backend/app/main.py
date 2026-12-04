# backend/app/main.py
from fastapi import FastAPI, Query, Header
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import vehicles, clients, sales
from app.utils.i18n import get_translation
import logging
import os

os.makedirs("app/logs", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app/logs/app.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

from app.models import Vehicle, Client, Sale

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Car Catalog API",
    description="API для каталогизатора автомобильного салона",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(vehicles.router, prefix="/api/vehicles", tags=["Vehicles"])
app.include_router(clients.router, prefix="/api/clients", tags=["Clients"])
app.include_router(sales.router, prefix="/api/sales", tags=["Sales"])

@app.get("/")
async def root(lang: str = Query("ru", description="Язык интерфейса: ru/en")):
    logger.info(f"Root endpoint accessed (lang={lang})")
    return {"message": get_translation("welcome", lang)}

@app.get("/health")
async def health_check(lang: str = Query("ru", description="Язык интерфейса: ru/en")):
    return {"status": get_translation("health", lang)}