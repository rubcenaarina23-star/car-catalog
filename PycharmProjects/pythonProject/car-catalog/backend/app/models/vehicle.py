# backend/app/models/vehicle.py
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base


class Vehicle(Base):
    """Базовый класс автомобиля (абстракция и инкапсуляция - пункт 2)"""
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(20), default="vehicle")  # Дискриминатор для полиморфизма

    vin = Column(String(17), unique=True, index=True, nullable=False)
    brand = Column(String(50), nullable=False)
    model = Column(String(50), nullable=False)
    year = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    color = Column(String(30), nullable=False)
    is_available = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    def calculate_discount(self, discount_type: str) -> float:
        """Полиморфный метод (переопределяется в наследниках)"""
        return 0.0

    __mapper_args__ = {
        "polymorphic_on": type,
        "polymorphic_identity": "vehicle",
    }


class Sedan(Vehicle):
    """Седан (наследование - пункт 2)"""
    __tablename__ = "sedans"

    # ВАЖНО: id является и Primary Key, и ForeignKey к vehicles.id
    id = Column(Integer, ForeignKey("vehicles.id"), primary_key=True)
    doors = Column(Integer, default=4)
    trunk_volume = Column(Float, default=450.0)

    def calculate_discount(self, discount_type: str) -> float:
        if discount_type == "cash":
            return self.price * 0.05  # 5% скидка за наличные
        return 0.0

    __mapper_args__ = {
        "polymorphic_identity": "sedan",
    }


class SUV(Vehicle):
    """Внедорожник (наследование - пункт 2)"""
    __tablename__ = "suvs"

    id = Column(Integer, ForeignKey("vehicles.id"), primary_key=True)
    four_wheel_drive = Column(Boolean, default=False)
    clearance = Column(Float, default=200.0)

    def calculate_discount(self, discount_type: str) -> float:
        if discount_type == "credit":
            return self.price * 0.03  # 3% скидка в кредит
        return 0.0

    __mapper_args__ = {
        "polymorphic_identity": "suv",
    }


class Truck(Vehicle):
    """Грузовик (наследование - пункт 2)"""
    __tablename__ = "trucks"

    id = Column(Integer, ForeignKey("vehicles.id"), primary_key=True)
    load_capacity = Column(Float, default=1000.0)

    def calculate_discount(self, discount_type: str) -> float:
        if discount_type == "trade_in":
            return self.price * 0.07  # 7% скидка при trade-in
        return 0.0

    __mapper_args__ = {
        "polymorphic_identity": "truck",
    }