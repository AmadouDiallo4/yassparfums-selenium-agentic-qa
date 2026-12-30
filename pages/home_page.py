from urllib.parse import urlparse

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.settings import EXPLICIT_WAIT

class HomePage:
    """Page Object minimal pour la page d'accueil de YASS Parfums (US_YASS_001)"""
    
    BODY = (By.TAG_NAME, "body")
    NAV_LINKS = (By.CSS_SELECTOR, "header a[href], nav a[href]")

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
    
    def find_category_link(self, keywords=("parfum", "soin", "categorie", "catégorie", "collection", "boutique")):
        """Retourne le premier lien de navigation/catégorie visible et cliquable correspondant aux mots-clés"""
        links = self.driver.find_elements(*self.NAV_LINKS)
        base_host = urlparse(self.driver.current_url).netloc
        
        
        for link in links:
            text = (link.text or "").strip().lower()
            href = (link.get_attribute("href") or "").strip()
            if not href or href.startswith("#") or href.startswith("mailto:") or href.startswith("tel:"):
                continue
            link_host = urlparse(href).netloc
            if link_host and link_host != base_host:
                continue
            if any(k in text or k in href.lower() for k in keywords):
                if link.is_displayed() and link.is_enabled():
                    return link
        return None
    