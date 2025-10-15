import pytest, allure
from common.assertions import assert_success_response, assert_error_response

@allure.title('Get user - positive')
def test_get_user_positive(api_client, new_user):
    user_id = new_user['id']
    assert user_id is not None
    resp = api_client.get_user(user_id)
    assert resp.status_code == 200
    body = resp.json()
    assert_success_response(body)

@allure.title('Get user - not found and invalid id')
@pytest.mark.parametrize('user_id, expected_status', [
    (99999, 404),
    ('abc', 404),
])
def test_get_user_negative(api_client, user_id, expected_status):
    resp = api_client.get_user(user_id)
    assert resp.status_code == expected_status
    body = resp.json()
    assert_error_response(body)
