class CartPage:

    def __init__(self, page):
        self.page = page

    def open_cart(self):

        self.page.click("id=cartur")

    def get_cart_product_name(self):

        self.page.wait_for_timeout(3000)

        return self.page.locator("//tbody/tr/td[2]").text_content()