import pytest
from utils.api_client import DummyClient

@pytest.fixture(scope="session")
def api_client():
    """Фикстура для создания экземпляра API клиента"""
    return DummyClient()


@pytest.fixture(scope="session")
def auth_data(api_client):
    """Фикстура для получения данных авторизации (один запрос на всю сессию)"""
    response = api_client.login("emilys", "emilyspass")
    assert response.status_code == 200, "Login failed"
    return response.json()  # <-- Возвращаем JSON


@pytest.fixture(scope="session")
def auth_token(auth_data):
    """Фикстура для получения токена авторизации"""
    return auth_data["accessToken"]


@pytest.fixture(scope="session")
def user_id(auth_data):
    """Фикстура для получения ID пользователя"""
    return auth_data["id"]


@pytest.fixture(scope="session")
def user_carts(api_client, auth_token, user_id):
    """Фикстура для получения корзин пользователя (один запрос)"""
    response = api_client.get_user_carts(user_id, token=auth_token)
    assert response.status_code == 200
    return response.json().get("carts", [])


@pytest.fixture(scope="session")
def existing_cart_id(user_carts):
    """Фикстура для получения ID существующей корзины"""
    assert len(user_carts) > 0, "У пользователя нет корзин"
    return user_carts[0]["id"]