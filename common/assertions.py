import pytest
import allure

def assert_success_response(resp_json):
    assert isinstance(resp_json, dict)
    assert resp_json.get('code') == 200 or resp_json.get('code') == 201

def assert_error_response(resp_json, expected_msg=None):
    assert isinstance(resp_json, dict)
    assert resp_json.get('data') is None
    assert 400 <= resp_json.get('code', 0) < 600
    if expected_msg:
        assert expected_msg in resp_json.get('msg', '')
