from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.settings import EXPLICIT_WAIT

class HomePage:
    """Page Object minimal pour la page d'accueil de YASS Parfums (US_YASS_001)"""
    
    BODY = (By.TAG_NAME, "body")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, EXPLICIT_WAIT)
    
    def open(self, url):
        """Ouvre l'URL spécifiée dans le navigateur"""
        self.driver.get(url)
        self.wait.until(EC.presence_of_element_located(self.BODY))
        
    def get_title(self):
        """Retourne le titre de la page"""
        return self.driver.title.strip()
    
    def get_body_text(self):
        """Retourne le texte du corps de la page"""
        return self.driver.find_element(*self.BODY).text.strip()
    