import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

def setup_selenium(driver_path='/path/to/chromedriver'):
    """Configura e inicializa la instancia de ChromeDriver en modo headless."""
    options = Options()
    options.headless = True
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    service = Service(driver_path)
    driver = webdriver.Chrome(service=service, options=options)
    return driver

def collect_data(driver, url):
    """Navega a la URL objetivo y extrae los textos de los elementos article."""
    driver.get(url)
    time.sleep(5) 
    tweets = driver.find_elements(By.CSS_SELECTOR, 'article')
    data = [tweet.text for tweet in tweets]
    return data