from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def browser_search(query):

    driver = webdriver.Chrome()

    driver.get("https://www.google.com")

    search = driver.find_element(
        By.NAME,
        "q"
    )

    search.send_keys(query)

    search.send_keys(Keys.RETURN)

    time.sleep(5)

    page_title = driver.title

    driver.quit()

    return page_title