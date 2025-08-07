from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementNotInteractableException
from selenium.common.exceptions import ElementClickInterceptedException
import time

driver = webdriver.Chrome()
driver.get("https://clickspeedtest.com/")

is_modal_present = False
modal = None

while is_modal_present == False:
  try:
    try:
      clicker_element = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "clicker")))

      clicker_style_display = clicker_element.get_attribute("style")

      if "display: inline-block" in clicker_style_display:
        clicker_element.click()
        print('a')
      else:
        is_modal_present = True
    except ElementNotInteractableException:
      continue
  except ElementClickInterceptedException:
    continue

time.sleep(8)
