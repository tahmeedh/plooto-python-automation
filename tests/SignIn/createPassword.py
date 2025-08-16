import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://app.plooto.com/#register/tahmeedhossain%40gmail.com/73f931f5-d832-468e-9004-7215939a6fab")
    page.get_by_label("Password *", exact=True).click()
    page.get_by_label("Password *", exact=True).fill("test1234!")
    page.get_by_label("Password *", exact=True).press("Tab")
    page.get_by_label("Confirm Password *").fill("test1234!")
    page.get_by_role("button", name="Continue").click()
    page.get_by_text("Must contain one or more").click()
    page.get_by_text("Password *Password *Must").click()
    page.get_by_label("Password *", exact=True).click()
    page.get_by_label("Password *", exact=True).fill("test1234!!")
    page.get_by_label("Confirm Password *").click()
    page.get_by_label("Confirm Password *").fill("test1234!!")
    page.get_by_role("button", name="Continue").click()
    
    page.get_by_text("Must contain one or more").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
