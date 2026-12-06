from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.add_backpack_btn = page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.cart_link = page.locator('.shopping_cart_link')
        self.checkout_btn = page.locator('[data-test="checkout"]')
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.continue_btn = page.locator('[data-test="continue"]')
        self.finish_btn = page.locator('[data-test="finish"]')
        self.complete_header = page.locator('.complete-header')

    def buy_backpack(self, fname: str, lname: str, zip_code: str):
        self.add_backpack_btn.click()
        self.cart_link.click()
        self.checkout_btn.click()
        self.first_name.fill(fname)
        self.last_name.fill(lname)
        self.postal_code.fill(zip_code)
        self.continue_btn.click()
        self.finish_btn.click()
