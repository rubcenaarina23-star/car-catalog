# backend/app/test_data.py
from app.database import SessionLocal, engine, Base
from app.models.vehicle import Vehicle, Sedan, SUV, Truck


def create_test_data():
    """Создание тестовых данных"""
    # 1. ВАЖНО: Создаем таблицы в базе данных, если их нет
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    # Проверяем, есть ли уже данные
    if db.query(Vehicle).first():
        print("База уже содержит данные")
        db.close()
        return

    test_vehicles = [
        Sedan(
            vin="WBA3A5C55CF256789",
            brand="BMW",
            model="3 Series",
            year=2022,
            price=45000.0,
            color="White",
            type="sedan",
            doors=4,
            trunk_volume=450.0
        ),
        SUV(
            vin="5YJSA1E26MF123456",
            brand="Tesla",
            model="Model X",
            year=2024,
            price=89000.0,
            color="Black",
            type="suv",
            four_wheel_drive=True,
            clearance=200.0
        ),
        Truck(
            vin="1FTFW1ET5DFC78901",
            brand="Ford",
            model="F-150",
            year=2023,
            price=62000.0,
            color="Blue",
            type="truck",
            load_capacity=1000.0
        ),
    ]

    for vehicle in test_vehicles:
        db.add(vehicle)

    db.commit()
    print(f"Добавлено {len(test_vehicles)} тестовых автомобилей")
    db.close()


if __name__ == "__main__":
    create_test_data()