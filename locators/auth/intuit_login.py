from playwright.sync_api import Page, Locator

class IntuitLoginPage:
    def __init__(self, page: Page):
        self.page = page
        # Intuit sign-in button on the main page
        self.intuit_sign_in_button: Locator = page.get_by_label("Sign in with Intuit")
        
        # Alternative selector using class if aria-label doesn't work
        self.intuit_sign_in_button_by_class: Locator = page.locator(".intuitSignInButton")
        
        # Intuit popup elements (these will be available after clicking the button)
        self.intuit_popup_email: Locator = page.get_by_test_id("IdentifierFirstInternationalUserIdInput")
        self.intuit_popup_password: Locator = page.get_by_test_id("currentPasswordInput")
        self.intuit_popup_sign_in: Locator = page.get_by_test_id("passwordVerificationContinueButton")
        self.intuit_popup_continue: Locator = page.get_by_test_id("IdentifierFirstSubmitButton")
        
    def click_intuit_sign_in(self):
        """Click the 'Sign in with Intuit' button to open the popup"""
        try:
            # Try using aria-label first
            self.intuit_sign_in_button.click()
        except:
            # Fallback to class selector
            self.intuit_sign_in_button_by_class.click()
    
    def wait_for_intuit_popup(self):
        """Wait for the Intuit popup to appear"""
        self.page.wait_for_selector("[data-testid='IdentifierFirstInternationalUserIdInput']", timeout=10000)
    
    def fill_intuit_credentials(self, email: str, password: str):
        """Fill in Intuit credentials in the popup"""
        # Wait for popup to be ready
        self.wait_for_intuit_popup()
        
        # Fill email and click continue
        self.intuit_popup_email.click()
        self.intuit_popup_email.fill(email)
        self.intuit_popup_continue.click()
        
        # Wait for password field to appear and fill it
        self.intuit_popup_password.wait_for(timeout=5000)
        self.intuit_popup_password.click()
        self.intuit_popup_password.fill(password)
        
    def submit_intuit_login(self):
        """Submit the Intuit login form"""
        self.intuit_popup_password.press("Enter")
        self.intuit_popup_sign_in.click()
    
    def complete_intuit_login(self, email: str, password: str):
        """Complete the entire Intuit login process"""
        self.click_intuit_sign_in()
        self.fill_intuit_credentials(email, password)
        self.submit_intuit_login()
    
    def click_intuit_sign_in_with_popup(self):
        """Click the Intuit sign-in button and return the popup page"""
        with self.page.expect_popup() as popup_info:
            self.intuit_sign_in_button.click()
        return popup_info.value
