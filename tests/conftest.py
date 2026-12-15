import pytest
from fastapi.testclient import TestClient

from app.api import creer_app
from app.service import Service
from tests.outils import AUJOURDHUI, poule_1


@pytest.fixture
def depot():
    """Situation de départ : poule 1 de quatre équipes, aucun match joué."""
    return poule_1()


@pytest.fixture
def service(depot):
    return Service(depot, aujourdhui=lambda: AUJOURDHUI)


@pytest.fixture
def client(service):
    return TestClient(creer_app(service))
