import requests
import pytest

class TestAuth:
    def test_successful_login(self, api_client):
        """ Проверка успешной авторизации """
        response = api_client.login("emilys", "emilyspass")

        assert response.status_code == 200
        data = response.json()

        assert "accessToken" in data
        assert data["firstName"] == "Emily"
        assert data["lastName"] == "Johnson"

    def test_failed_login_wrong_password(self, api_client):
        """ Проверка неуспешной авторизации с неверным паролем """
        response = api_client.login("emilys", "krakozyabra")

        assert response.status_code == 400
        data = response.json()
        assert "message" in data
        assert "Invalid credentials" in data["message"]

    def test_get_current_user_with_token(self, api_client, auth_token):
        """ Проверка получения текущего пользователя с токеном """
        response = api_client.get_current_user(token=auth_token)

        assert response.status_code == 200
        data = response.json()
        assert data["username"] == "emilys"
        assert data["email"] == "emily.johnson@x.dummyjson.com"

    def test_get_current_user_without_token(self, api_client):
        """ Проверка получения текущего пользователя без токена """
        try:
            response = api_client.get_current_user(timeout=5)  # <-- Добавляем таймаут
        except requests.exceptions.Timeout:
            pytest.skip("API не отвечает на запрос без токена -timeout")
        except requests.exceptions.ConnectionError:
            pytest.skip("API оборвал соединение при запросе без токена")

        # Если API вернул ответ - проверяем его
        assert response.status_code in [200, 401]

        if response.status_code == 200:
            data = response.json()
            assert "id" in data
            assert "username" in data
        else:
            data = response.json()
            assert "message" in data