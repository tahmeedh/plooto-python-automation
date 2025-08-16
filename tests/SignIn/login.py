import re
from playwright.sync_api import sync_playwright, Page
import pytest

@pytest.mark.usefixtures("context")
def test_navigate_to_plooto_registration(page: Page):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://app.plooto.com")
    page.get_by_label("Email *", exact=True).click()
    page.get_by_label("Email *", exact=True).fill("tahmeedhossain@gmail.com")
    page.get_by_label("Email *", exact=True).press("Tab")
    page.get_by_label("Password *", exact=True).fill("test1234!")
    page.get_by_role("button", name="Continue").click()
    # Wait for the page to load
    page.wait_for_load_state("domcontentloaded")
    
    # Verify the page has loaded by checking the URL
   
    
    # Optional: Keep browser open for inspection
    page.wait_for_timeout(2000)

