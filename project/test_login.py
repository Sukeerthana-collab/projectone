from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from pages.login_page import LoginPage
import time
import pytest
# def test_login():
#     driver=webdriver.Chrome()
#     driver.implicitly_wait(1000000000000)
#     driver.get("https://www.saucedemo.com/?hl=en-GB")
#     driver.find_element(By.XPATH,'//input[@id="user-name"]').send_keys("standard_user")
#     time.sleep(10)
#     driver.find_element(By.XPATH,'//input[@placeholder="Password"]').send_keys("secrett_sauce")
#     driver.find_element(By.XPATH,'//input[@type="submit"]').click()
#     time.sleep(10)
#     print(driver.title)
#     driver.quit()
# test_login()


# def test_login():
#     driver=webdriver.Chrome()
#     driver.get("https://www.saucedemo.com/?hl=en-GB")
#     time.sleep(10)
#     login_OBJ=LoginPage(driver)
#     login_OBJ.login("standard_user","secret_sauce")
#     time.sleep(10)
#     driver.quit()
@pytest.mark.smoke
# @pytest.mark.skip
@pytest.mark.parametrize("username,password",[("locked_out_user","secret_sauce"),("standard_user","secret_sauce"),("problem_user","secret_sauce")])
def test_login(driver,username,password):
    print("In login page")
    driver.get("https://www.saucedemo.com/?hl=en-GB")
    login_OBJ=LoginPage(driver)
    login_OBJ.login(username,password)
    time.sleep(10)
    # assert "inventory" in driver.current_url 
    # driver.quit()
