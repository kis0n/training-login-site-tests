class LoginPage:
    def __init__(self, page, base_url):
        self.page = page
        self.base_url = base_url
        self.login_input = page.locator("#login")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("#error-message")
        self.page_title = page.locator("#page-title")

    def open(self):
        self.page.goto(self.base_url)

    def fill_login(self, login):
        self.login_input.fill(login)

    def fill_password(self, password):
        self.password_input.fill(password)

    def click_login_button(self):
        self.login_button.click()
