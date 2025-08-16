from playwright.sync_api import Playwright

def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(
        viewport={"width": 1280, "height": 720},
        base_url="https://app.plooto.com"
    )
    yield context
    context.close()
    browser.close()

projects = [
    {
        "name": "chromium",
        "use": {
            "browserName": "chromium",
        },
    },
]

test_dir = "./tests"
