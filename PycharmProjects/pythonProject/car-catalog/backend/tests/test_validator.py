# backend/tests/test_validator.py
import pytest
from app.utils.validator import validate_vin, validate_phone, validate_email, validate_license_plate


class TestVINValidation:
    """Тесты валидации VIN-кода (Пункт 9 задания)"""

    def test_valid_vin(self):
        """Корректный VIN должен проходить валидацию"""
        assert validate_vin("WBA3A5C55CF256789") is True
        assert validate_vin("1HGBH41JXMN109186") is True
        assert validate_vin("5YJSA1E26MF123456") is True

    def test_invalid_vin_too_short(self):
        """VIN короче 17 символов должен отклоняться"""
        assert validate_vin("WBA3A5C55CF25678") is False

    def test_invalid_vin_too_long(self):
        """VIN длиннее 17 символов должен отклоняться"""
        assert validate_vin("WBA3A5C55CF2567890") is False

    def test_invalid_vin_contains_forbidden_letters(self):
        """VIN не должен содержать I, O, Q"""
        assert validate_vin("WBA3A5C55CF25678I") is False
        assert validate_vin("WBA3A5C55CF25678O") is False
        assert validate_vin("WBA3A5C55CF25678Q") is False

    def test_invalid_vin_special_characters(self):
        """VIN не должен содержать спецсимволы"""
        assert validate_vin("WBA3A5C55CF25678!") is False
        assert validate_vin("WBA3A5C55CF25678@") is False


class TestPhoneValidation:
    """Тесты валидации телефона"""

    def test_valid_phone_belarus(self):
        """Белорусский формат телефона"""
        assert validate_phone("+375291234567") is True
        assert validate_phone("+375-29-123-45-67") is True

    def test_valid_phone_international(self):
        """Международный формат"""
        assert validate_phone("+1-555-123-4567") is True

    def test_invalid_phone_letters(self):
        """Телефон не должен содержать буквы"""
        assert validate_phone("+375ABC123456") is False


class TestEmailValidation:
    """Тесты валидации email"""

    def test_valid_email(self):
        """Корректный email"""
        assert validate_email("user@example.com") is True
        assert validate_email("test.user@domain.org") is True

    def test_invalid_email_no_at(self):
        """Email без @ невалиден"""
        assert validate_email("userexample.com") is False

    def test_invalid_email_no_domain(self):
        """Email без домена невалиден"""
        assert validate_email("user@") is False


class TestLicensePlateValidation:
    """Тесты валидации гос. номера (белорусский формат)"""

    def test_valid_plate(self):
        """Корректный белорусский номер"""
        assert validate_license_plate("7777AA-7") is True
        assert validate_license_plate("1234AB-1") is True

    def test_invalid_plate_format(self):
        """Некорректный формат номера"""
        assert validate_license_plate("ABC-123") is False
        assert validate_license_plate("12345AA-7") is False