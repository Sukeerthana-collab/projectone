from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class add_to_cart:
    def __init__(self,driver):
        self.driver=driver
    def inventory(self):
        # time.sleep(10)
        element=WebDriverWait(self.driver,100).until(EC.element_to_be_clickable((By.XPATH,"(//button[contains(@class,'btn_inventory')])[1]")))
        element.click()
        # self.driver.find_element(By.CSS_SELECTOR,'(//button[contains(@class,"btn_inventory")])[1]').click()
        # self.text_after_click=self.driver.find_element(By.XPATH,"(//button[text()='Add to cart'])[1]").click()
        
    def get_button_text(self):
        return self.driver.find_element(By.XPATH,"(//button[text()='Remove'])[1]").text
        