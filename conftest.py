import pytest
from clients.pet_client import PetClient

BASE_URL = "https://petstore.swagger.io/v2"

@pytest.fixture(scope="session")
def pet_client():
    return PetClient(BASE_URL)
