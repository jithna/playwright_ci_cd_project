from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_phone_name_validation(browser_page):

    home = HomePage(browser_page)
    product = ProductPage(browser_page)
    cart = CartPage(browser_page)

    # Open Website
    home.open_website()

    # Select Phone
    home_page_phone = home.select_phone("Iphone 6 32gb")

    # Product Name
    details_page_phone = product.get_product_name()

    assert home_page_phone == details_page_phone

    # Add To Cart
    product.add_to_cart()

    browser_page.wait_for_timeout(3000)

    # Open Cart
    cart.open_cart()

    browser_page.wait_for_timeout(3000)

    # Get Cart Name
    cart_phone = cart.get_cart_product_name()

    print("Home Page :", home_page_phone)
    print("Cart Page :", cart_phone)

    assert home_page_phone == cart_phone


    