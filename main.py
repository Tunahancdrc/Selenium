from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


service = Service(r"C:\Windows\chromedriver.exe")
driver = webdriver.Chrome(service=service)
driver.maximize_window()


driver.get("https://dev.management.file-security.icredible.com/auth/signin")


driver.find_element(By.NAME, "email").send_keys("mtunahancadirci@gmail.com")
driver.find_element(By.NAME, "password").send_keys("Tunahancadirci25@")


driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


input("Tarayıcıyı kapatmak için Enter’a bas...")

driver.quit()
