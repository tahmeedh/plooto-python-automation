import pytest
from helpers.auth import login
from helpers.clients import add_client


def test_add_client_flow(page):
    url = "https://app.plooto.com"
    page.goto(url)
    # Login
    login(page, "tahmeedhossain@gmail.com", "Test1234!")
    
    # Add a client
    add_client(
        page,
        business_name="Car2Me",
        phone="604-555-9911",
        country="Canada",
        province="British Columbia",
        industry="Software & Technology"
    )
    
    # Assert that the next screen/section is visible (example: check for a Continue button or success message)
    assert page.get_by_role("button", name="Back").is_visible(), "Expected 'Back' button to be visible after adding client."
