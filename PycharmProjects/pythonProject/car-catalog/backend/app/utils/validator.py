# backend/app/utils/validator.py
import re
import logging

logger = logging.getLogger(__name__)

def validate_vin(vin: str) -> bool:
    """
    Валидация VIN-кода регулярным выражением
    VIN должен содержать 17 символов (буквы и цифры, без I, O, Q)
    """
    pattern = r'^[A-HJ-NPR-Z0-9]{17}$'
    is_valid = bool(re.match(pattern, vin))
    logger.debug(f"VIN validation: {vin} -> {is_valid}")
    return is_valid

def validate_phone(phone: str) -> bool:
    """Валидация номера телефона"""
    pattern = r'^\+?[0-9\s\-\(\)]{10,20}$'
    return bool(re.match(pattern, phone))

def validate_email(email: str) -> bool:
    """Валидация email"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def validate_license_plate(plate: str) -> bool:
    """Валидация гос. номера автомобиля (белорусский формат)"""
    pattern = r'^\d{4}[A-Z]{2}-\d$'
    return bool(re.match(pattern, plate))