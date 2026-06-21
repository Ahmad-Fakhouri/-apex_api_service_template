from __future__ import annotations

from apex_api.domain import Customer, CustomerAlreadyExistsError, CustomerNotFoundError


class CustomerRepository:
    def __init__(self) -> None:
        self._customers: dict[str, Customer] = {}

    def add(self, customer: Customer) -> Customer:
        if customer.customer_id in self._customers:
            raise CustomerAlreadyExistsError(customer.customer_id)
        self._customers[customer.customer_id] = customer
        return customer

    def get(self, customer_id: str) -> Customer:
        try:
            return self._customers[customer_id]
        except KeyError as exc:
            raise CustomerNotFoundError(customer_id) from exc

    def is_available(self) -> bool:
        return True

