from contextlib import contextmanager


@contextmanager
def step(title):
    print(f"\nSTEP: {title}")
    yield


class TestLogin:
    def test_valid_login(self, login_page):
        with step("Открыть страницу"):
            login_page.open()

        with step("Ввести валидный логин"):
            login_page.fill_login("student")

        with step("Ввести валидный пароль"):
            login_page.fill_password("password123")

        with step("Нажать на кнопку"):
            login_page.click_login_button()

        with step("Проверить успешный вход"):
            actual_title = login_page.page_title.text_content()
            assert actual_title == "Добро пожаловать", "Заголовок страницы не совпал с ожидаемым"

    def test_invalid_login(self, login_page):
        with step("Открыть страницу"):
            login_page.open()

        with step("Ввести неверный логин"):
            login_page.fill_login("wrong_user")

        with step("Ввести неверный пароль"):
            login_page.fill_password("wrong_pass")

        with step("Нажать кнопку логина"):
            login_page.click_login_button()

        with step("Проверить ошибку"):
            assert login_page.error_message.is_visible(), "Сообщение об ошибке не отобразилось"
            actual_error_text = login_page.error_message.text_content()
            assert actual_error_text == "Некорректные логин или пароль", "Текст ошибки не совпал с ожидаемым"
