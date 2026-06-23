class TestCarts:
    """Тесты корзины с использованием существующих данных"""

    def test_get_user_carts(self, api_client, auth_token, user_id):
        """ Проверка получения корзин пользователя """
        response = api_client.get_user_carts(user_id, token=auth_token)

        assert response.status_code == 200
        data = response.json()
        assert "carts" in data

    def test_get_cart_by_id(self, api_client, auth_token, existing_cart_id):
        """ Проверка получения корзины по idшнику """
        response = api_client.get_cart_by_id(existing_cart_id, token=auth_token)

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == existing_cart_id
        assert "products" in data
        assert "total" in data

    def test_update_cart(self, api_client, auth_token, existing_cart_id):
        """ Проверка обновления корзины """
        updated_products = [
            {"id": 1, "quantity": 3},
            {"id": 3, "quantity": 2}
        ]
        response = api_client.update_cart(existing_cart_id, updated_products, token=auth_token)

        assert response.status_code in [200, 404]

    def test_delete_cart(self, api_client, auth_token, existing_cart_id):
        """ Проверка удаления корзины """
        response = api_client.delete_cart(existing_cart_id, token=auth_token)

        assert response.status_code in [200, 404]

    def test_get_nonexistent_cart(self, api_client, auth_token):
        """ Негативная проверка: получение несуществующей корзины """
        response = api_client.get_cart_by_id(99999, token=auth_token)

        assert response.status_code == 404
        data = response.json()
        assert "message" in data