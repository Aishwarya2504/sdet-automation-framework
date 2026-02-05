from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import LoginPage

def test_valid_login():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()

    login = LoginPage(driver)
    login.login("tomsmith", "SuperSecretPassword!")

    assert "secure area" in driver.page_source.lower()
    driver.quit()
