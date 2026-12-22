"""Usage: python selenium_test.py http://localhost:8080 [--headless]"""
import json, sys, time, urllib.request
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

URL = next((a for a in sys.argv[1:] if a.startswith("http")), "http://localhost:8080").rstrip("/")
opts = webdriver.ChromeOptions()
if "--headless" in sys.argv:
    opts.add_argument("--headless=new")
driver = webdriver.Chrome(options=opts)
wait = WebDriverWait(driver, 15)
title = f"Selenium Book {int(time.time())}"
titles = lambda: driver.execute_script("return [...document.querySelectorAll('.book-title')].map(e => e.textContent)")
try:
    driver.get(URL)
    assert driver.title == "Library Book Manager"
    wait.until(lambda d: d.find_element(By.ID, "db-engine").text == "MySQL")
    print("[PASS] TC1 homepage loads, backend connected to MySQL")

    driver.find_element(By.ID, "title").send_keys(title)
    driver.find_element(By.ID, "author").send_keys("Selenium")
    driver.find_element(By.ID, "add-btn").click()
    wait.until(lambda d: title in titles())
    print("[PASS] TC2 add-book form works")

    books = json.load(urllib.request.urlopen(URL + "/api/books"))
    assert any(b["title"] == title for b in books)
    print("[PASS] TC3 API returns the new book")
    driver.save_screenshot("selenium_result.png")

    driver.find_element(By.XPATH, f"//tr[td[text()='{title}']]//button").click()
    wait.until(lambda d: title not in titles())
    print("[PASS] TC4 delete button works")
    print("RESULT: 4 passed, 0 failed")
finally:
    driver.quit()
