from playwright.sync_api import Page, Locator

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email_input: Locator = page.get_by_label("Email Address *")
        self.password_input: Locator = page.get_by_label("Password *")
        self.sign_in_button: Locator = page.get_by_role("button", name="Sign In", exact=True)

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.sign_in_button.click()
