import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.dépendances import obtenir_restriction_service
from app.AccèsAuxDonnées.DAO.RestrictionsDAO import RestrictionsDAO
from app.Métier.Services.RestrictionsService import RestrictionsService

@pytest.fixture
def dao_test() -> RestrictionsDAO:
    return RestrictionsDAO([])

@pytest.fixture
def client() -> TestClient:
    return TestClient(app)

@pytest.fixture(autouse=True)
def isoler_restrictions_http(dao_test):
    service_test = RestrictionsService(dao_test)
    anciennes = dict(app.dependency_overrides)
    app.dependency_overrides[obtenir_restriction_service] = lambda: service_test

    try:
        yield
    finally:
        app.dependency_overrides.clear()
        app.dependency_overrides.update(anciennes)