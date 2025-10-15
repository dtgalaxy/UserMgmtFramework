import pytest, allure
from common.assertions import assert_success_response, assert_error_response

@allure.title('Delete user - positive')
def test_delete_user_positive(api_client, fake):
    # create a fresh user
    payload = {'username': fake.user_name(), 'email': fake.email(), 'password': 'pwd1234'}
    r = api_client.create_user(payload)
    assert r.status_code == 200
    uid = r.json()['data']['id']
    resp = api_client.delete_user(uid)
    assert resp.status_code == 200
    assert_success_response(resp.json())

@allure.title('Delete user - non-existent')
def test_delete_user_nonexistent(api_client):
    resp = api_client.delete_user(99999)
    assert resp.status_code == 404
    assert_error_response(resp.json())
