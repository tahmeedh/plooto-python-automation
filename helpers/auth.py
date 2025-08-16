from locators.auth.login import LoginPage

def login(page, email, password):
    login_page = LoginPage(page)
    login_page.login(email, password)
