from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:5000")
time.sleep(2)

# Click Issue
issue_btn = driver.find_element(By.ID, "issue-btn")
issue_btn.click()
time.sleep(2)

status = driver.find_element(By.ID, "status").text
print("After Issue:", status)

# Click Return
return_btn = driver.find_element(By.ID, "return-btn")
return_btn.click()
time.sleep(2)

updated_status = driver.find_element(By.ID, "status").text
print("After Return:", updated_status)

time.sleep(3)
driver.quit()
