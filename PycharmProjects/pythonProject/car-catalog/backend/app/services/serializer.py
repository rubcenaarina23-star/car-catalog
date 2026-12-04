# backend/app/services/serializer.py
import json
import xml.etree.ElementTree as ET
import pickle
import logging
from typing import List, Dict, Any
from xml.dom import minidom

logger = logging.getLogger(__name__)


class CatalogSerializer:
    """Сервис сериализации каталога автомобилей (Пункт 7 задания)"""

    @staticmethod
    def to_json(vehicles: List[Dict[str, Any]]) -> str:
        """Сериализация в JSON"""
        return json.dumps(vehicles, indent=2, ensure_ascii=False)

    @staticmethod
    def from_json(json_data: str) -> List[Dict[str, Any]]:
        """Десериализация из JSON"""
        return json.loads(json_data)

    @staticmethod
    def to_xml(vehicles: List[Dict[str, Any]]) -> str:
        """Сериализация в XML"""
        root = ET.Element("catalog")
        root.set("version", "1.0")
        root.set("export_date", "2025-11-25")

        for vehicle in vehicles:
            v_elem = ET.SubElement(root, "vehicle")
            v_elem.set("id", str(vehicle.get("id", "")))

            for key, value in vehicle.items():
                if key != "id":
                    child = ET.SubElement(v_elem, key)
                    child.text = str(value)

        # Форматируем XML для красивого вывода
        rough_string = ET.tostring(root, encoding="unicode")
        reparsed = minidom.parseString(rough_string)
        return reparsed.toprettyxml(indent="  ")

    @staticmethod
    def from_xml(xml_data: str) -> List[Dict[str, Any]]:
        """Десериализация из XML"""
        vehicles = []
        root = ET.fromstring(xml_data)

        for v_elem in root.findall("vehicle"):
            vehicle = {}
            vehicle["id"] = v_elem.get("id")

            for child in v_elem:
                vehicle[child.tag] = child.text

            vehicles.append(vehicle)

        return vehicles

    @staticmethod
    def to_binary(vehicles: List[Dict[str, Any]]) -> bytes:
        """Бинарная сериализация (pickle)"""
        return pickle.dumps(vehicles)

    @staticmethod
    def from_binary(binary_data: bytes) -> List[Dict[str, Any]]:
        """Десериализация из бинарного формата"""
        return pickle.loads(binary_data)