# backend/app/utils/i18n.py
from typing import Dict

# Словари переводов
TRANSLATIONS = {
    "ru": {
        "welcome": "Добро пожаловать в каталог автомобилей",
        "health": "здоров",
        "vehicle_created": "Автомобиль успешно создан",
        "vehicle_updated": "Автомобиль обновлён",
        "vehicle_deleted": "Автомобиль удалён",
        "vehicle_not_found": "Автомобиль не найден",
        "vin_exists": "VIN уже существует",
        "invalid_vin": "Некорректный VIN-код",
        "available": "В наличии",
        "sold": "Продано",
        "catalog": "Каталог",
        "add_vehicle": "Добавить авто",
        "refresh": "Обновить",
        "export": "Экспорт каталога",
        "save": "Сохранить в базу",
        "success": "Успех",
        "error": "Ошибка",
        "vin_label": "VIN-код (17 символов):",
        "brand_label": "Марка:",
        "model_label": "Модель:",
        "year_label": "Год выпуска:",
        "price_label": "Цена ($):",
        "color_label": "Цвет:",
        "type_label": "Тип кузова:",
        "sedan": "Седан",
        "suv": "Внедорожник",
        "truck": "Грузовик",
    },
    "en": {
        "welcome": "Welcome to Car Catalog",
        "health": "healthy",
        "vehicle_created": "Vehicle created successfully",
        "vehicle_updated": "Vehicle updated",
        "vehicle_deleted": "Vehicle deleted",
        "vehicle_not_found": "Vehicle not found",
        "vin_exists": "VIN already exists",
        "invalid_vin": "Invalid VIN code",
        "available": "Available",
        "sold": "Sold",
        "catalog": "Catalog",
        "add_vehicle": "Add Vehicle",
        "refresh": "Refresh",
        "export": "Export Catalog",
        "save": "Save to Database",
        "success": "Success",
        "error": "Error",
        "vin_label": "VIN Code (17 characters):",
        "brand_label": "Brand:",
        "model_label": "Model:",
        "year_label": "Year:",
        "price_label": "Price ($):",
        "color_label": "Color:",
        "type_label": "Body Type:",
        "sedan": "Sedan",
        "suv": "SUV",
        "truck": "Truck",
    }
}

def get_translation(key: str, lang: str = "ru") -> str:
    """Получить перевод по ключу и языку"""
    return TRANSLATIONS.get(lang, TRANSLATIONS["ru"]).get(key, key)