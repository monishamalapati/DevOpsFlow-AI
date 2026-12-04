
import pytest

from app import calculate_order_total, get_application_status


def test_order_total_without_tax():
    assert calculate_order_total(100, 2) == 200


def test_order_total_with_tax():
    assert calculate_order_total(100, 2, 0.18) == 236


def test_order_total_with_decimal_price():
    assert calculate_order_total(49.99, 2, 0.10) == 109.98


def test_negative_price():
    with pytest.raises(ValueError):
        calculate_order_total(-100, 2)


def test_zero_quantity():
    with pytest.raises(ValueError):
        calculate_order_total(100, 0)


def test_invalid_tax_rate():
    with pytest.raises(ValueError):
        calculate_order_total(100, 2, 1.5)


def test_application_status():
    result = get_application_status()

    assert result["application"] == "DevOpsFlow AI"
    assert result["status"] == "healthy"
    assert result["version"] == "1.0.0"
