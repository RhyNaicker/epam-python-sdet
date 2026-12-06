import pytest
from db.models import SessionLocal
from api.order_api import OrderAPIClient

@pytest.fixture(scope='function')
def db_session():
    session = SessionLocal()
    yield session
    session.close()

@pytest.fixture(scope='session')
def api_client():
    return OrderAPIClient()
