import pytest
from common.config_reader import load_config
from api.client import UserAPI
from faker import Faker
import allure

@pytest.fixture(scope='session')
def config():
    return load_config()

@pytest.fixture(scope='session')
def api_client(config):
    return UserAPI(config['base_url'])

@pytest.fixture
def fake():
    return Faker()

@pytest.fixture
def new_user(api_client, fake):
    payload = {
        'username': fake.user_name(),
        'email': fake.email(),
        'password': 'P@ssw0rd123'
    }
    resp = api_client.create_user(payload)
    try:
        data = resp.json()
        user_id = data.get('data', {}).get('id')
    except Exception:
        user_id = None
    yield {'payload': payload, 'id': user_id, 'resp': resp}
    # cleanup
    if user_id:
        api_client.delete_user(user_id)
