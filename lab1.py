from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time


driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

# driver.implicitly_wait(1)

# driver.execute_script("window.scrollBy(0, 300)")

# driver.implicitly_wait(1)

login_div = driver.find_element(By.CLASS_NAME, "login-box")
user_text_box = login_div.find_element(by=By.NAME, value="user-name")
user_text_box.send_keys("standard_user")

pass_text_box = login_div.find_element(by=By.NAME, value="password")
pass_text_box.send_keys("secret_sauce")

driver.implicitly_wait(3)
login_button = login_div.find_element(By.ID, "login-button")
login_button.click()

time.sleep(5)
right_div = driver.find_element(By.CLASS_NAME, "right_component")

filter = right_div.find_element(By.CLASS_NAME, "product_sort_container")
filter_select = Select(filter)
filter_select.select_by_value("az")

inventory_divs = driver.find_elements(By.CLASS_NAME, "inventory_item")

driver.execute_script("window.scrollBy(0, 700)")
cart_btn = inventory_divs[-1].find_element(By.TAG_NAME, "button")

cart_btn.click()
driver.implicitly_wait(3)
cart_div = driver.find_element(By.CLASS_NAME, "shopping_cart_container")
cart_div.find_element(By.CLASS_NAME, "shopping_cart_link").click()

time.sleep(3)
driver.implicitly_wait(3)
cart_footer_div = driver.find_element(By.CLASS_NAME, "cart_footer")
cart_footer_btn = cart_footer_div.find_element(By.TAG_NAME, "button")
cart_footer_btn.click()
driver.implicitly_wait(3)


time.sleep(20)
driver.quit()
