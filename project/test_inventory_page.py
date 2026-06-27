from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from pages.inventory_page import add_to_cart
from pages.login_page import LoginPage

import time

    

def test_inventory(driver):
    driver.get("https://www.saucedemo.com/?hl=en-GB")
    # driver.get("https://www.saucedemo.com/?hl=en-GB")
    login_OBJ=LoginPage(driver)
    login_OBJ.login("standard_user","secret_sauce")
    add_to_cart_obj=add_to_cart(driver)
    add_to_cart_obj.inventory()
    time.sleep(10)
    # driver.quit()
    actual_text=add_to_cart_obj.get_button_text()
    print(actual_text)
    expected_text="Remove"
    assert actual_text==expected_text,f"Expected text{expected_text} , but got {actual_text}"

