# backend/app/routers/sales.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import logging

from app.database import get_db
from app.models import Sale, Vehicle, Client
from app.schemas import SaleCreate, SaleResponse

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/", response_model=SaleResponse, status_code=status.HTTP_201_CREATED)
async def create_sale(sale: SaleCreate, db: Session = Depends(get_db)):
    """Оформление продажи автомобиля"""
    # Проверка существования авто и клиента
    vehicle = db.query(Vehicle).filter(Vehicle.id == sale.vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    if not vehicle.is_available:
        raise HTTPException(status_code=400, detail="Vehicle is not available")

    client = db.query(Client).filter(Client.id == sale.client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    # Расчет скидки (паттерн Strategy - пункт 2)
    discount_amount = vehicle.calculate_discount(sale.discount_type)
    final_price = vehicle.price - discount_amount

    # Создание продажи
    db_sale = Sale(
        vehicle_id=sale.vehicle_id,
        client_id=sale.client_id,
        final_price=final_price,
        discount_type=sale.discount_type,
        discount_amount=discount_amount
    )
    db.add(db_sale)

    # Помечаем авто как проданное
    vehicle.is_available = False

    db.commit()
    db.refresh(db_sale)

    logger.info(f"Sale created: Vehicle {vehicle.vin} sold to {client.name}")
    return db_sale


@router.get("/", response_model=List[SaleResponse])
async def get_sales(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получение истории продаж"""
    sales = db.query(Sale).offset(skip).limit(limit).all()
    return sales