from datetime import UTC, date, datetime, timedelta
from decimal import Decimal

import pytest
from fastapi import HTTPException
from pydantic import ValidationError

from auth_service.auth import hash_password, verify_password
from backend.models import Car, Record
from backend.services import check_mileage, check_record_date, months_between


def test_car_strips_names():
    car = Car(brand="  Toyota ", model=" Camry  ", year=2020, mileage=1000)
    assert car.brand == "Toyota"
    assert car.model == "Camry"


def test_car_rejects_blank_and_bad_year():
    with pytest.raises(ValidationError):
        Car(brand="   ", model="Camry")
    with pytest.raises(ValidationError):
        Car(brand="Toyota", model="Camry", year=1900)


def test_record_validation():
    today = datetime.now(UTC).date()
    rec = Record(car_id=1, date=today, kind="ТО", cost=Decimal("1500.50"))
    assert rec.kind == "ТО"

    with pytest.raises(ValidationError):
        Record(car_id=1, date=today + timedelta(days=1), kind="ТО")
    with pytest.raises(ValidationError):
        Record(car_id=1, date=today, kind="Неизвестно")


def test_months_between():
    assert months_between(date(2025, 1, 5), date(2025, 1, 20)) == 1
    assert months_between(date(2024, 1, 1), date(2025, 1, 1)) == 13


def test_check_mileage():
    car = {"id": 1, "mileage": 50000}
    check_mileage(car, 50000)
    with pytest.raises(HTTPException) as exc:
        check_mileage(car, 40000)
    assert exc.value.status_code == 409


def test_check_record_date():
    car = {"year": 2020}
    rec = Record(car_id=1, date=date(2019, 6, 1), kind="Ремонт")
    with pytest.raises(HTTPException) as exc:
        check_record_date(rec, car)
    assert exc.value.status_code == 422


def test_password_hash_and_verify():
    hashed = hash_password("secret123")
    assert verify_password("secret123", hashed)
    assert not verify_password("wrong", hashed)
