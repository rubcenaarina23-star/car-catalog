# frontend/api_client.py
import requests
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

BASE_URL = "http://127.0.0.1:8000/api"

class CarCatalogAPI:
    @staticmethod
    def get_vehicles():
        try:
            response = requests.get(f"{BASE_URL}/vehicles/")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Ошибка получения списка авто: {e}")
            return []

    @staticmethod
    def add_vehicle(vehicle_data: dict):
        try:
            response = requests.post(f"{BASE_URL}/vehicles/", json=vehicle_data)
            response.raise_for_status()
            logger.info(f"Авто добавлено: {vehicle_data.get('vin')}")
            return {"success": True, "data": response.json()}
        except requests.exceptions.HTTPError as e:
            error_detail = response.json().get("detail", str(e))
            logger.error(f"Ошибка бэкенда: {error_detail}")
            return {"success": False, "error": error_detail}
        except requests.exceptions.RequestException as e:
            logger.error(f"Ошибка соединения: {e}")
            return {"success": False, "error": "Нет связи с сервером"}

    @staticmethod
    def update_vehicle(vehicle_id: int, vehicle_data: dict):
        try:
            response = requests.put(f"{BASE_URL}/vehicles/{vehicle_id}", json=vehicle_data)
            response.raise_for_status()
            logger.info(f"Авто обновлено: ID={vehicle_id}")
            return {"success": True, "data": response.json()}
        except requests.exceptions.HTTPError as e:
            error_detail = response.json().get("detail", str(e))
            return {"success": False, "error": error_detail}
        except requests.exceptions.RequestException as e:
            return {"success": False, "error": "Нет связи с сервером"}

    @staticmethod
    def delete_vehicle(vehicle_id: int):
        try:
            response = requests.delete(f"{BASE_URL}/vehicles/{vehicle_id}")
            response.raise_for_status()
            logger.info(f"Авто удалено: ID={vehicle_id}")
            return {"success": True}
        except requests.exceptions.RequestException as e:
            return {"success": False, "error": "Нет связи с сервером"}

    @staticmethod
    def toggle_status(vehicle_id: int):
        try:
            response = requests.patch(f"{BASE_URL}/vehicles/{vehicle_id}/status")
            response.raise_for_status()
            return {"success": True, "data": response.json()}
        except requests.exceptions.RequestException as e:
            return {"success": False, "error": "Нет связи с сервером"}

    @staticmethod
    def calculate_discount(vehicle_id: int, discount_type: str):
        try:
            response = requests.post(f"{BASE_URL}/vehicles/{vehicle_id}/calculate-discount?discount_type={discount_type}")
            response.raise_for_status()
            return {"success": True, "data": response.json()}
        except requests.exceptions.RequestException as e:
            return {"success": False, "error": "Нет связи с сервером"}