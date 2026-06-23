import requests

class DummyClient:
    BASE_URL = "https://dummyjson.com"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def login(self, username, password):
        """ Авторизация пользователя """
        url = f"{self.BASE_URL}/auth/login"
        payload = {"username": username, "password": password}
        response = self.session.post(url, json=payload)
        return response

    def get_current_user(self, token=None):
        """ Получение текущего пользователя """
        url = f"{self.BASE_URL}/auth/me"
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        response = self.session.get(url, headers=headers)
        return response

    def get_user_carts(self, user_id, token=None):
        """ Получение корзин пользователя """
        url = f"{self.BASE_URL}/carts/user/{user_id}"
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        response = self.session.get(url, headers=headers)
        return response

    def get_cart_by_id(self, cart_id, token=None):
        """ Получение корзины по id """
        url = f"{self.BASE_URL}/carts/{cart_id}"
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        response = self.session.get(url, headers=headers)
        return response

    def add_cart(self, user_id, products, token=None):
        """ Создание новой корзины """
        url = f"{self.BASE_URL}/carts/add"
        payload = {
            "userId": user_id,
            "products": products
        }
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        response = self.session.post(url, json=payload, headers=headers)
        return response

    def update_cart(self, cart_id, products, token=None):
        """ Обновление корзины """
        url = f"{self.BASE_URL}/carts/{cart_id}"
        payload = {
            "products": products
        }
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        response = self.session.put(url, json=payload, headers=headers)
        return response

    def delete_cart(self, cart_id, token=None):
        """ Удаление корзины """
        url = f"{self.BASE_URL}/carts/{cart_id}"
        headers = {}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        response = self.session.delete(url, headers=headers)
        return response

