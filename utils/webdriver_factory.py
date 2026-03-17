from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from utils.config import WINDOW_WIDTH, WINDOW_HEIGHT


def create_driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.set_window_size(WINDOW_WIDTH, WINDOW_HEIGHT)
    return driver