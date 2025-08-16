from playwright.sync_api import Page
import pytest
from locators.auth.login import LoginPage
from locators.select_your_company import SelectYourCompanyPage

@pytest.mark.usefixtures("context")
def test_navigate_to_plooto_registration(page: Page):
    url = "https://app.plooto.com"
    page.goto(url)
    login_page = LoginPage(page)
    login_page.login("tahmeedhossain@gmail.com", "Test1234!")
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(5000)  # Wait longer for page to fully load
    
    # Debug: Check what's on the page
    print(f"Current page title: {page.title()}")
    print(f"Current URL: {page.url}")
    
    # Wait a bit more and try to find the company section
    page.wait_for_timeout(3000)
    
    company_page = SelectYourCompanyPage(page)
    assert company_page.is_company_section_visible(), "Expected 'Select your company' section to be visible after login"
    page.wait_for_timeout(2000)
