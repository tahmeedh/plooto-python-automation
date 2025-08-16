from locators.clients.add_client import AddClientPage

def add_client(page, business_name, phone, country, province, industry):
    add_client_page = AddClientPage(page)
    add_client_page.fill_client_info(business_name, phone, country, province, industry)
