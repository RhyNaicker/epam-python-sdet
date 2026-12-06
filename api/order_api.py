from playwright.sync_api import Page
import requests

class OrderAPIClient:
    BASE_URL = 'https://jsonplaceholder.typicode.com'

    def health_check(self):
        res = requests.get(f'{self.BASE_URL}/posts/1', timeout=10)
        return res.status_code

    def sync_order_to_backend(self, customer: str, item: str, price: float):
        payload = {'customer': customer, 'item': item, 'price': price, 'status': 'CONFIRMED'}
        return requests.post(f'{self.BASE_URL}/posts', json=payload, timeout=10)
