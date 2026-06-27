from selenium import webdriver
from selenium.webdriver.common.by import By
class LoginPage:
    def __init__(self,driver):
        self.driver=driver
    def login(self,user,pwd):
        self.driver.find_element(By.XPATH,'//input[@id="user-name"]').send_keys(user)
        self.driver.find_element(By.XPATH,'//input[@placeholder="Password"]').send_keys(pwd)
        self.driver.find_element(By.XPATH,'//input[@type="submit"]').click()
        