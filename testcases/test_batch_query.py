import pytest, allure
from common.assertions import assert_success_response

@allure.title('Batch query users - positive and pagination')
def test_batch_query_positive(api_client, fake):
    # create couple users
    for _ in range(3):
        api_client.create_user({'username': fake.user_name(), 'email': fake.email(), 'password': 'p'})
    resp = api_client.batch_query({'page':1, 'size':2, 'keyword': ''})
    assert resp.status_code == 200
    body = resp.json()
    assert_success_response(body)
    assert 'list' in body['data']

@allure.title('Batch query - empty page')
def test_batch_query_empty(api_client):
    resp = api_client.batch_query({'page':999, 'size':10})
    assert resp.status_code == 200
    body = resp.json()
    assert_success_response(body)
    assert body['data']['list'] == []
