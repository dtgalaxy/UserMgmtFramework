import pytest, allure
from common.assertions import assert_success_response, assert_error_response

@allure.title('Update user email - positive')
def test_update_email_positive(api_client, new_user, fake):
    user_id = new_user['id']
    new_email = fake.email()
    resp = api_client.update_user(user_id, {'email': new_email})
    assert resp.status_code == 200
    body = resp.json()
    assert_success_response(body)
    # verify updated
    resp2 = api_client.get_user(user_id)
    assert resp2.status_code == 200
    assert resp2.json()['data']['email'] == new_email

@allure.title('Update user email - negatives')
@pytest.mark.parametrize('payload, expected_status', [
    ({}, 400),
    ({'email': 'invalid'}, 400),
])
def test_update_email_negatives(api_client, new_user, payload, expected_status):
    user_id = new_user['id']
    resp = api_client.update_user(user_id, payload)
    assert resp.status_code == expected_status
    assert_error_response(resp.json())
