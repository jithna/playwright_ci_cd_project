class ProductPage:

    def __init__(self, page):
        self.page = page

    def get_product_name(self):

        return self.page.locator(".name").text_content()

    def add_to_cart(self):

        self.page.click("text=Add to cart")

        self.page.on("dialog", lambda dialog: dialog.accept())