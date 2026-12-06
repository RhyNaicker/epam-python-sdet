from locust import HttpUser, task, between

class StoreLoadUser(HttpUser):
    wait_time = between(1, 2)

    Ptask
    def check_products_api(self):
        self.client.get('/posts/1')
