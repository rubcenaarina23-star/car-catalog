# backend/app/routers/vehicles.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
import logging

from app.database import get_db
from app.models import Vehicle, Sedan, SUV, Truck
from app.schemas import VehicleCreate, VehicleUpdate, VehicleResponse
from app.utils.validator import validate_vin
from app.utils.i18n import get_translation

from app.services.serializer import CatalogSerializer
from fastapi.responses import JSONResponse, Response
import os

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/", response_model=VehicleResponse, status_code=status.HTTP_201_CREATED)
async def create_vehicle(vehicle: VehicleCreate, db: Session = Depends(get_db)):
    """Создание нового автомобиля (Паттерн Factory - пункт 2)"""
    if not validate_vin(vehicle.vin):
        raise HTTPException(status_code=400, detail="Invalid VIN format")

    db_vehicle_check = db.query(Vehicle).filter(Vehicle.vin == vehicle.vin).first()
    if db_vehicle_check:
        raise HTTPException(status_code=400, detail="VIN already exists")

    vehicle_data = vehicle.model_dump()
    v_type = vehicle_data.pop("type")

    # Фабрика: создаем экземпляр конкретного класса в зависимости от типа
    if v_type == "sedan":
        db_vehicle = Sedan(**vehicle_data)
    elif v_type == "suv":
        db_vehicle = SUV(**vehicle_data)
    elif v_type == "truck":
        db_vehicle = Truck(**vehicle_data)
    else:
        db_vehicle = Vehicle(**vehicle_data)

    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)

    logger.info(f"Vehicle created: {db_vehicle.vin} (Type: {db_vehicle.type})")
    return db_vehicle


@router.get("/", response_model=List[VehicleResponse])
async def get_vehicles(
        skip: int = 0,
        limit: int = 100,
        brand: str = None,
        is_available: bool = None,
        db: Session = Depends(get_db)
):
    query = db.query(Vehicle)
    if brand:
        query = query.filter(Vehicle.brand == brand)
    if is_available is not None:
        query = query.filter(Vehicle.is_available == is_available)

    vehicles = query.offset(skip).limit(limit).all()
    return vehicles


@router.get("/{vehicle_id}", response_model=VehicleResponse)
async def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle


@router.put("/{vehicle_id}", response_model=VehicleResponse)
async def update_vehicle(
        vehicle_id: int,
        vehicle_update: VehicleUpdate,
        db: Session = Depends(get_db)
):
    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    for key, value in vehicle_update.model_dump(exclude_unset=True).items():
        setattr(vehicle, key, value)

    db.commit()
    db.refresh(vehicle)
    logger.info(f"Vehicle updated: {vehicle.vin}")
    return vehicle


@router.delete("/{vehicle_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    db.delete(vehicle)
    db.commit()
    logger.info(f"Vehicle deleted: {vehicle.vin}")
    return None

@router.get("/export/json")
async def export_catalog_json(db: Session = Depends(get_db)):
    """Экспорт каталога в JSON (Пункт 7)"""
    vehicles = db.query(Vehicle).all()
    vehicles_data = [
        {
            "id": v.id,
            "vin": v.vin,
            "brand": v.brand,
            "model": v.model,
            "year": v.year,
            "price": v.price,
            "color": v.color,
            "type": v.type,
            "is_available": v.is_available
        }
        for v in vehicles
    ]

    json_data = CatalogSerializer.to_json(vehicles_data)

    # Сохраняем в файл
    os.makedirs("exports", exist_ok=True)
    with open("exports/catalog.json", "w", encoding="utf-8") as f:
        f.write(json_data)

    logger.info(f"Экспорт в JSON: {len(vehicles_data)} автомобилей")
    return JSONResponse(content=vehicles_data, media_type="application/json")


@router.get("/export/xml")
async def export_catalog_xml(db: Session = Depends(get_db)):
    """Экспорт каталога в XML (Пункт 7)"""
    vehicles = db.query(Vehicle).all()
    vehicles_data = [
        {
            "id": v.id,
            "vin": v.vin,
            "brand": v.brand,
            "model": v.model,
            "year": v.year,
            "price": v.price,
            "color": v.color,
            "type": v.type,
            "is_available": v.is_available
        }
        for v in vehicles
    ]

    xml_data = CatalogSerializer.to_xml(vehicles_data)

    # Сохраняем в файл
    os.makedirs("exports", exist_ok=True)
    with open("exports/catalog.xml", "w", encoding="utf-8") as f:
        f.write(xml_data)

    logger.info(f"Экспорт в XML: {len(vehicles_data)} автомобилей")
    return Response(content=xml_data, media_type="application/xml")


@router.get("/export/binary")
async def export_catalog_binary(db: Session = Depends(get_db)):
    """Экспорт каталога в бинарном формате (Пункт 7)"""
    vehicles = db.query(Vehicle).all()
    vehicles_data = [
        {
            "id": v.id,
            "vin": v.vin,
            "brand": v.brand,
            "model": v.model,
            "year": v.year,
            "price": v.price,
            "color": v.color,
            "type": v.type,
            "is_available": v.is_available
        }
        for v in vehicles
    ]

    binary_data = CatalogSerializer.to_binary(vehicles_data)

    # Сохраняем в файл
    os.makedirs("exports", exist_ok=True)
    with open("exports/catalog.bin", "wb") as f:
        f.write(binary_data)

    logger.info(f"Экспорт в бинарном формате: {len(vehicles_data)} автомобилей")
    return Response(content=binary_data, media_type="application/octet-stream")

@router.put("/{vehicle_id}")
async def update_vehicle(vehicle_id: int, vehicle_data: VehicleCreate, db: Session = Depends(get_db)):
    """Обновление автомобиля (CRUD - Update)"""
    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail=get_translation("vehicle_not_found"))

    # Проверяем VIN на уникальность (если меняется)
    if vehicle_data.vin != vehicle.vin:
        existing = db.query(Vehicle).filter(Vehicle.vin == vehicle_data.vin).first()
        if existing:
            raise HTTPException(status_code=400, detail=get_translation("vin_exists"))

    # Обновляем поля
    vehicle.vin = vehicle_data.vin
    vehicle.brand = vehicle_data.brand
    vehicle.model = vehicle_data.model
    vehicle.year = vehicle_data.year
    vehicle.price = vehicle_data.price
    vehicle.color = vehicle_data.color
    vehicle.type = vehicle_data.type

    db.commit()
    db.refresh(vehicle)

    logger.info(f"Автомобиль обновлён: ID={vehicle_id}")
    return {"message": get_translation("vehicle_updated"), "vehicle": vehicle}


@router.delete("/{vehicle_id}")
async def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    """Удаление автомобиля (CRUD - Delete)"""
    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail=get_translation("vehicle_not_found"))

    db.delete(vehicle)
    db.commit()

    logger.info(f"Автомобиль удалён: ID={vehicle_id}")
    return {"message": get_translation("vehicle_deleted")}


@router.patch("/{vehicle_id}/status")
async def update_vehicle_status(vehicle_id: int, db: Session = Depends(get_db)):
    """Смена статуса автомобиля (В наличии / Продано)"""
    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail=get_translation("vehicle_not_found"))

    vehicle.is_available = not vehicle.is_available
    db.commit()
    db.refresh(vehicle)

    status = "available" if vehicle.is_available else "sold"
    logger.info(f"Статус автомобиля изменён: ID={vehicle_id}, status={status}")
    return {"message": f"Status updated to {status}", "is_available": vehicle.is_available}


@router.post("/{vehicle_id}/calculate-discount")
async def calculate_discount(vehicle_id: int,
                             discount_type: str = Query(..., description="Тип скидки: cash/credit/trade_in"),
                             db: Session = Depends(get_db)):
    """Расчёт скидки (Паттерн Strategy - Пункт 2)"""
    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail=get_translation("vehicle_not_found"))

    # Применяем паттерн Strategy через метод модели
    discount = vehicle.calculate_discount(discount_type)
    final_price = vehicle.price - discount
    discount_percent = (discount / vehicle.price) * 100 if vehicle.price > 0 else 0

    return {
        "vehicle_id": vehicle_id,
        "original_price": vehicle.price,
        "discount_type": discount_type,
        "discount_amount": discount,
        "discount_percent": round(discount_percent, 2),
        "final_price": final_price
    }