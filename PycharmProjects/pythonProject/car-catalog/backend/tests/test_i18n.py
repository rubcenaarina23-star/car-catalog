# backend/tests/test_i18n.py
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.utils.i18n import get_translation

client = TestClient(app)


class TestI18n:
    """Тесты локализации (Пункт 8 задания)"""

    def test_get_translation_ru(self):
        """Получение перевода на русском"""
        assert get_translation("welcome", "ru") == "Добро пожаловать в каталог автомобилей"
        assert get_translation("health", "ru") == "здоров"

    def test_get_translation_en(self):
        """Получение перевода на английском"""
        assert get_translation("welcome", "en") == "Welcome to Car Catalog"
        assert get_translation("health", "en") == "healthy"

    def test_get_translation_default(self):
        """По умолчанию используется русский"""
        assert get_translation("welcome") == "Добро пожаловать в каталог автомобилей"

    def test_root_endpoint_ru(self):
        """Корневой эндпоинт на русском"""
        response = client.get("/?lang=ru")
        assert response.status_code == 200
        assert response.json()["message"] == "Добро пожаловать в каталог автомобилей"

    def test_root_endpoint_en(self):
        """Корневой эндпоинт на английском"""
        response = client.get("/?lang=en")
        assert response.status_code == 200
        assert response.json()["message"] == "Welcome to Car Catalog"

    def test_health_endpoint_ru(self):
        """Health check на русском"""
        response = client.get("/health?lang=ru")
        assert response.status_code == 200
        assert response.json()["status"] == "здоров"

    def test_health_endpoint_en(self):
        """Health check на английском"""
        response = client.get("/health?lang=en")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"