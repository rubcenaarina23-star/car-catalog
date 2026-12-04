# backend/tests/test_models.py
import pytest
from app.models.vehicle import Vehicle, Sedan, SUV, Truck


class TestVehicleModels:
    """Тесты моделей автомобилей (Пункт 2 - ООП и наследование)"""

    def test_create_base_vehicle(self):
        """Создание базового объекта Vehicle"""
        vehicle = Vehicle(
            vin="WBA3A5C55CF256789",
            brand="BMW",
            model="3 Series",
            year=2022,
            price=45000.0,
            color="White",
            type="vehicle",
            is_available=True  # Явно задаем значение
        )
        assert vehicle.vin == "WBA3A5C55CF256789"
        assert vehicle.brand == "BMW"
        assert vehicle.price == 45000.0
        assert vehicle.is_available is True

    def test_create_sedan(self):
        """Создание седана (наследование)"""
        sedan = Sedan(
            vin="WBA3A5C55CF256789",
            brand="BMW",
            model="3 Series",
            year=2022,
            price=45000.0,
            color="White",
            type="sedan",
            doors=4,
            trunk_volume=450.0
        )
        assert sedan.doors == 4
        assert sedan.trunk_volume == 450.0
        assert isinstance(sedan, Vehicle)  # Проверка наследования


class TestDiscountStrategy:
    """Тесты паттерна Strategy для расчета скидок (Пункт 2)"""

    def test_sedan_cash_discount(self):
        """Скидка 5% за наличные для седана"""
        sedan = Sedan(
            vin="WBA3A5C55CF256789",
            brand="BMW",
            model="3 Series",
            year=2022,
            price=45000.0,
            color="White",
            type="sedan"
        )
        discount = sedan.calculate_discount("cash")
        assert discount == 2250.0  # 45000 * 0.05

    def test_sedan_no_discount_for_credit(self):
        """Для седана нет скидки в кредит"""
        sedan = Sedan(
            vin="WBA3A5C55CF256789",
            brand="BMW",
            model="3 Series",
            year=2022,
            price=45000.0,
            color="White",
            type="sedan"
        )
        discount = sedan.calculate_discount("credit")
        assert discount == 0.0

    def test_suv_credit_discount(self):
        """Скидка 3% в кредит для внедорожника"""
        suv = SUV(
            vin="5YJSA1E26MF123456",
            brand="Tesla",
            model="Model X",
            year=2024,
            price=89000.0,
            color="White",
            type="suv"
        )
        discount = suv.calculate_discount("credit")
        assert discount == 2670.0  # 89000 * 0.03

    def test_truck_trade_in_discount(self):
        """Скидка 7% при trade-in для грузовика"""
        truck = Truck(
            vin="1FTFW1ET5DFC78901",
            brand="Ford",
            model="F-150",
            year=2023,
            price=62000.0,
            color="Blue",
            type="truck"
        )
        discount = truck.calculate_discount("trade_in")
        assert discount == 4340.0  # 62000 * 0.07

    def test_base_vehicle_no_discount(self):
        """Базовый Vehicle не имеет скидок"""
        vehicle = Vehicle(
            vin="WBA3A5C55CF256789",
            brand="BMW",
            model="3 Series",
            year=2022,
            price=45000.0,
            color="White",
            type="vehicle"
        )
        discount = vehicle.calculate_discount("cash")
        assert discount == 0.0