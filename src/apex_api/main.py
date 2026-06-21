from __future__ import annotations

from fastapi import Depends, FastAPI, HTTPException, status

from apex_api.config import Settings, load_settings
from apex_api.domain import CustomerAlreadyExistsError, CustomerNotFoundError
from apex_api.repository import CustomerRepository
from apex_api.schemas import CustomerCreate, CustomerRead, HealthRead
from apex_api.service import CustomerService

app = FastAPI(title="Apex API Service Template", version="0.1.0")
repository = CustomerRepository()


def get_repository() -> CustomerRepository:
    return repository


def get_service(repo: CustomerRepository = Depends(get_repository)) -> CustomerService:
    return CustomerService(repo)


def get_settings() -> Settings:
    return load_settings()


@app.get("/health", response_model=HealthRead)
def health(
    settings: Settings = Depends(get_settings),
    repo: CustomerRepository = Depends(get_repository),
) -> HealthRead:
    return HealthRead(
        service=settings.service_name,
        environment=settings.environment,
        status="ok",
        repository_available=repo.is_available(),
    )


@app.post("/customers", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
def create_customer(
    payload: CustomerCreate,
    service: CustomerService = Depends(get_service),
) -> CustomerRead:
    try:
        customer = service.create_customer(payload)
    except CustomerAlreadyExistsError as exc:
        raise HTTPException(status_code=409, detail="customer already exists") from exc
    return CustomerRead(**customer.__dict__)


@app.get("/customers/{customer_id}", response_model=CustomerRead)
def get_customer(
    customer_id: str,
    service: CustomerService = Depends(get_service),
) -> CustomerRead:
    try:
        customer = service.get_customer(customer_id)
    except CustomerNotFoundError as exc:
        raise HTTPException(status_code=404, detail="customer not found") from exc
    return CustomerRead(**customer.__dict__)

