import pytest, allure
from common.assertions import assert_success_response, assert_error_response

@allure.title('Create user - positive case')
def test_create_user_positive(api_client, fake):
    payload = {'username': fake.user_name(), 'email': fake.email(), 'password': 'Pass1234'}
    resp = api_client.create_user(payload)
    assert resp.status_code == 200
    body = resp.json()
    assert_success_response(body)

@allure.title('Create user - missing fields')
@pytest.mark.parametrize('payload', [
    ({'email': 'a@b.com', 'password': 'p'}),
    ({'username': 'u1', 'password': 'p'}),
    ({'username': '', 'email': 'a@b.com', 'password': 'p'}),
])
def test_create_user_missing_fields(api_client, payload):
    resp = api_client.create_user(payload)
    assert resp.status_code == 400
    body = resp.json()
    assert_error_response(body)
