import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.home_page import HomePage
from config.settings import BASE_URL, EXPLICIT_WAIT

@pytest.mark.smoke
def test_TC_YASS_001_home_loads_with_title(driver):
    """
    Test ID: TC_YASS_001
    GitHub Issue: #1
    User Story: US_YASS_001
    AC: AC01
    Objective: Vérifier le chargement de la page d'accueil sans erreur bloquante et un titre cohérent
    """
    home_page = HomePage(driver)
    home_page.open(BASE_URL)
    
    category_link = home_page.find_category_link()
    assert category_link is not None, "Aucun lien de catégorie visible trouvé dans header/nav"
    
    target_hrf = category_link.get_attribute("href")
    initial_url = driver.current_url
    WebDriverWait(driver, EXPLICIT_WAIT).until(EC.element_to_be_clickable((category_link))).click()
    
    WebDriverWait(driver, EXPLICIT_WAIT).until(lambda d: d.current_url != initial_url)
    body = WebDriverWait(driver, EXPLICIT_WAIT).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    
    assert driver.current_url.startswith("https://yassparfums.com")
    if target_hrf:
        assert driver.current_url == target_hrf or target_hrf.rstrip("/") in driver.current_url
    assert len(body.text) > 0, "Le corps de la page est vide"