from playwright.sync_api import Page, Locator

class SelectYourCompanyPage:
    def __init__(self, page: Page):
        self.page = page
        self.company_section: Locator = page.get_by_role("heading", name="Select your company")

    def is_company_section_visible(self) -> bool:
        return self.company_section.is_visible()
