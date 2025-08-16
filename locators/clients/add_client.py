from playwright.sync_api import Page, Locator

class AddClientPage:
    def __init__(self, page: Page):
        self.page = page
        self.select_company: Locator = page.get_by_label("Select Company *")
        
        self.add_client_button: Locator = page.get_by_role("button", name="Add client")
        self.company_option: Locator = page.get_by_role("option", name="Cars2U")
        self.legal_business_name: Locator = page.get_by_label("Client's Legal Business Name *")
        self.phone_number: Locator = page.get_by_label("Client's Phone Number *")
        self.country: Locator = page.get_by_label("Country *")
        self.country_option: Locator = page.get_by_role("option", name="Canada")
        self.province: Locator = page.get_by_label("Province *")
        self.province_option: Locator = page.get_by_text("British Columbia")
        self.industry: Locator = page.get_by_label("Industry *")
        self.industry_option: Locator = page.get_by_role("option", name="Software & Technology")
        self.continue_button: Locator = page.get_by_role("button", name="Continue")

    def fill_client_info(self, business_name, phone, country, province, industry):
        self.page.wait_for_timeout(2000)
        
        # Click Add Client button
        self.add_client_button.click()
        self.page.wait_for_timeout(1000)
        
        # Click and fill legal business name
        self.legal_business_name.click()
        self.legal_business_name.fill(business_name)
        self.page.wait_for_timeout(500)
        
        # Fill phone number
        self.phone_number.click()
        self.phone_number.fill(phone)
        self.page.wait_for_timeout(500)
        
        # Select country
        self.country.click()
        self.page.wait_for_timeout(500)
        self.country_option.click()
        self.page.wait_for_timeout(500)
        
        # Select province
        self.province.click()
        self.page.wait_for_timeout(500)
        self.province_option.click()
        self.page.wait_for_timeout(500)
        
        # Select industry
        self.industry.click()
        self.page.wait_for_timeout(500)
        self.industry_option.click()
        self.page.wait_for_timeout(1000)
        
        # Click continue button
        self.continue_button.click()
