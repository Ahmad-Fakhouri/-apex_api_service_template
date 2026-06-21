import pytest

from apex_api.domain import CustomerAlreadyExistsError, CustomerNotFoundError
from apex_api.repository import CustomerRepository
from apex_api.schemas import CustomerCreate
from apex_api.service import CustomerService


def test_create_and_get_customer() -> None:
    service = CustomerService(CustomerRepository())
    payload = CustomerCreate(
        customer_id="cust_001",
        email="ada@example.com",
        full_name="Ada Lovelace",
    )

    created = service.create_customer(payload)
    loaded = service.get_customer("cust_001")

    assert created == loaded
    assert loaded.email == "ada@example.com"


def test_duplicate_customer_is_rejected() -> None:
    service = CustomerService(CustomerRepository())
    payload = CustomerCreate(
        customer_id="cust_001",
        email="ada@example.com",
        full_name="Ada Lovelace",
    )

    service.create_customer(payload)

    with pytest.raises(CustomerAlreadyExistsError):
        service.create_customer(payload)


def test_missing_customer_raises_domain_error() -> None:
    service = CustomerService(CustomerRepository())

    with pytest.raises(CustomerNotFoundError):
        service.get_customer("missing")
