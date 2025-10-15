import requests
from common.logger import get_logger
logger = get_logger(__name__)

class UserAPI:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')

    def create_user(self, payload):
        url = f"{self.base_url}/users"
        logger.debug(f"POST {url} - payload: {payload}")
        return requests.post(url, json=payload)

    def get_user(self, user_id):
        url = f"{self.base_url}/users/{user_id}"
        logger.debug(f"GET {url}")
        return requests.get(url)

    def update_user(self, user_id, payload):
        url = f"{self.base_url}/users/{user_id}"
        logger.debug(f"PUT {url} - payload: {payload}")
        return requests.put(url, json=payload)

    def delete_user(self, user_id):
        url = f"{self.base_url}/users/{user_id}"
        logger.debug(f"DELETE {url}")
        return requests.delete(url)

    def batch_query(self, params=None):
        url = f"{self.base_url}/users"
        logger.debug(f"GET {url} - params: {params}")
        return requests.get(url, params=params or {})
