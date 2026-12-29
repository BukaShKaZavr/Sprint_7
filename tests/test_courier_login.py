import allure
import pytest
import data


class TestCourierLogin:

    @allure.title('Позитивная проверка логина курьера')
    def test_login_success(self, create_and_delete_courier, requests_object):
        payload = {
            'login': create_and_delete_courier[0],
            'password': create_and_delete_courier[1]
        }
        response = requests_object.login_courier(payload)
        r = response.json()

        assert response.status_code == 200
        assert r['id']

    @allure.title('Негативная проверка логина курьера с отсутствием данных в полях')
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_login_failure(self, field, create_and_delete_courier, requests_object):
        payload = {
            'login': create_and_delete_courier[0],
            'password': create_and_delete_courier[1]
        }
        payload[field] = ''
        response = requests_object.login_courier(payload)
        r = response.json()

        assert response.status_code == 400
        assert r['message'] == data.login_not_all_fields_message

    @allure.title('Негативная проверка логина курьера с невалидными данными')
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_login_incorrect_field(self, field, create_and_delete_courier, requests_object):
        payload = {
            'login': create_and_delete_courier[0],
            'password': create_and_delete_courier[1]
        }
        payload[field] = payload[field] + 'x'
        response = requests_object.login_courier(payload)
        r = response.json()

        assert response.status_code == 404
        assert r['message'] == data.login_invalid_data_message