from __future__ import annotations

from apex_api.domain import Customer
from apex_api.repository import CustomerRepository
from apex_api.schemas import CustomerCreate


class CustomerService:
    def __init__(self, repository: CustomerRepository) -> None:
        self._repository = repository

    def create_customer(self, payload: CustomerCreate) -> Customer:
        customer = Customer(
            customer_id=payload.customer_id,
            email=str(payload.email),
            full_name=payload.full_name,
        )
        return self._repository.add(customer)

    def get_customer(self, customer_id: str) -> Customer:
        return self._repository.get(customer_id)

