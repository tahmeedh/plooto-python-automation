from playwright.sync_api import sync_playwright, Page
import pytest

@pytest.mark.usefixtures("context")
def test_navigate_to_plooto_registration(page: Page):
    url = "https://app.plooto.com"
    page.goto(url)
    
    # Wait for the page to load
    page.wait_for_load_state("domcontentloaded")
    
    # Verify the page has loaded by checking the URL
    assert page.url == url, f"Expected URL to be {url}, but got {page.url}"
    
    # Optional: Keep browser open for inspection
    page.wait_for_timeout(2000)
