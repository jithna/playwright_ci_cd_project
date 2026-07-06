class HomePage:

    def __init__(self, page):
        self.page = page

    def open_website(self):
        self.page.goto("https://www.demoblaze.com")

    def select_phone(self, phone_name):

        self.page.click(f"text={phone_name}")

        return phone_name