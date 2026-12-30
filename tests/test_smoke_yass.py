import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait 

    
from config.settings import BASE_URL
from pages.home_page import HomePage

@pytest.mark.smoke
def test_yassparfums_home_accessible(driver):
    """Vérifier l'accès minimal à la page d'accueil de YASS parfums (US_YASS_001)."""
    home_page = HomePage(driver)
    home_page.open(BASE_URL)

    assert driver.current_url.startswith("https://yassparfums.com")
    assert home_page.get_title() != ""
    assert home_page.get_body_text() != ""
    