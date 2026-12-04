# backend/tests/test_serializer.py
import pytest
from app.services.serializer import CatalogSerializer


class TestCatalogSerializer:
    """Тесты сериализации (Пункт 7 задания)"""

    def setup_method(self):
        """Тестовые данные"""
        self.test_vehicles = [
            {
                "id": 1,
                "vin": "WBA3A5C55CF256789",
                "brand": "BMW",
                "model": "3 Series",
                "year": 2022,
                "price": 45000.0,
                "color": "White",
                "type": "sedan",
                "is_available": True
            },
            {
                "id": 2,
                "vin": "5YJSA1E26MF123456",
                "brand": "Tesla",
                "model": "Model X",
                "year": 2024,
                "price": 89000.0,
                "color": "Black",
                "type": "suv",
                "is_available": True
            }
        ]

    def test_json_serialization(self):
        """Сериализация в JSON"""
        json_data = CatalogSerializer.to_json(self.test_vehicles)
        assert isinstance(json_data, str)
        assert "BMW" in json_data
        assert "Tesla" in json_data

    def test_json_deserialization(self):
        """Десериализация из JSON"""
        json_data = CatalogSerializer.to_json(self.test_vehicles)
        result = CatalogSerializer.from_json(json_data)
        assert len(result) == 2
        assert result[0]["brand"] == "BMW"

    def test_xml_serialization(self):
        """Сериализация в XML"""
        xml_data = CatalogSerializer.to_xml(self.test_vehicles)
        assert isinstance(xml_data, str)
        assert "<catalog" in xml_data
        assert "<brand>BMW</brand>" in xml_data
        assert "<brand>Tesla</brand>" in xml_data

    def test_xml_deserialization(self):
        """Десериализация из XML"""
        xml_data = CatalogSerializer.to_xml(self.test_vehicles)
        result = CatalogSerializer.from_xml(xml_data)
        assert len(result) == 2
        assert result[0]["brand"] == "BMW"
        assert result[1]["model"] == "Model X"

    def test_binary_serialization(self):
        """Бинарная сериализация"""
        binary_data = CatalogSerializer.to_binary(self.test_vehicles)
        assert isinstance(binary_data, bytes)
        assert len(binary_data) > 0

    def test_binary_deserialization(self):
        """Десериализация из бинарного формата"""
        binary_data = CatalogSerializer.to_binary(self.test_vehicles)
        result = CatalogSerializer.from_binary(binary_data)
        assert len(result) == 2
        assert result[0]["vin"] == "WBA3A5C55CF256789"

    def test_roundtrip_json(self):
        """Полный цикл: сериализация → десериализация JSON"""
        json_data = CatalogSerializer.to_json(self.test_vehicles)
        result = CatalogSerializer.from_json(json_data)
        assert result == self.test_vehicles

    def test_roundtrip_xml(self):
        """Полный цикл: сериализация → десериализация XML"""
        xml_data = CatalogSerializer.to_xml(self.test_vehicles)
        result = CatalogSerializer.from_xml(xml_data)
        # XML хранит всё как строки, поэтому сравниваем основные поля
        assert len(result) == len(self.test_vehicles)
        assert result[0]["vin"] == self.test_vehicles[0]["vin"]
        assert result[1]["brand"] == self.test_vehicles[1]["brand"]

    def test_roundtrip_binary(self):
        """Полный цикл: сериализация → десериализация бинарный"""
        binary_data = CatalogSerializer.to_binary(self.test_vehicles)
        result = CatalogSerializer.from_binary(binary_data)
        assert result == self.test_vehicles