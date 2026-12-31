from urllib.parse import urlparse

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.settings import EXPLICIT_WAIT

class HomePage:
    """Page Object minimal pour la page d'accueil de YASS Parfums (US_YASS_001)"""
    
    BODY = (By.TAG_NAME, "body")
    NAV_LINKS = (By.CSS_SELECTOR, "header a[href], nav a[href]")

    MAIN = (By.CSS_SELECTOR, "main")
    CATALOG_ITEMS = (
        By.CSS_SELECTOR,
        "main article, main .product, main .products, .product-item, ul.products li, [data-product-id]"
    )
    CATALOG_FALLBACK_ITEMS = (
        By.CSS_SELECTOR,
        "main li.product, main [class*='product-card'], main [class*='product-item'], main article, main li"
    )

    VOLATILE_TOKENS = (
        "banner", "popup", "pop-up", "modal", "newsletter",
        "cookie", "promo", "promotion", "toast"
    )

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
        self.wait.until(EC.presence_of_all_elements_located(self.NAV_LINKS))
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

    def wait_link_clickable(self, link):
        """Attend qu'un lien soit effectivement affiché et activé."""
        self.wait.until(lambda d: link.is_displayed() and link.is_enabled())

    @staticmethod
    def _same_site(host_a, host_b):
        a = (host_a or "").lower()
        b = (host_b or "").lower()
        return a == b or a.endswith(f".{b}") or b.endswith(f".{a}")

    def _is_volatile_element(self, element):
        attrs = " ".join([
            element.get_attribute("class") or "",
            element.get_attribute("id") or "",
            element.get_attribute("aria-label") or "",
            element.get_attribute("data-testid") or "",
        ]).lower()
        return any(token in attrs for token in self.VOLATILE_TOKENS)

    def _looks_like_listing_item(self, element):
        if not element.is_displayed() or self._is_volatile_element(element):
            return False
        text = (element.text or "").strip()
        classes = (element.get_attribute("class") or "").lower()
        has_img = bool(element.find_elements(By.CSS_SELECTOR, "img"))
        has_link = bool(element.find_elements(By.CSS_SELECTOR, "a[href]"))
        return bool(text) and (has_img or has_link or "product" in classes)

    def get_visible_catalog_items(self):
        """Retourne des éléments de listing visibles hors composants volatiles."""
        def _catalog_context_ready(d):
            has_main = bool(d.find_elements(*self.MAIN))
            has_primary = bool(d.find_elements(*self.CATALOG_ITEMS))
            has_fallback = bool(d.find_elements(*self.CATALOG_FALLBACK_ITEMS))
            return has_main or has_primary or has_fallback

        self.wait.until(_catalog_context_ready)

        # 1) Sélecteur principal
        primary = self.driver.find_elements(*self.CATALOG_ITEMS)
        visible_primary = [el for el in primary if self._looks_like_listing_item(el)]
        if visible_primary:
            return visible_primary

        # 2) Fallback contrôlé (même zone main, toujours filtré)
        fallback = self.driver.find_elements(*self.CATALOG_FALLBACK_ITEMS)
        visible_fallback = [el for el in fallback if self._looks_like_listing_item(el)]
        return visible_fallback

    def click_category_and_wait_listing(self, link):
        """
        Clique une catégorie et attend une navigation vers une page liste
        avec éléments de catalogue visibles.
        """
        start_url = self.driver.current_url
        start_host = urlparse(start_url).netloc
        existing_handles = set(self.driver.window_handles)

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", link)
        self.wait_link_clickable(link)
        link.click()

        def _navigated_or_new_tab(d):
            new_handles = [h for h in d.window_handles if h not in existing_handles]
            if new_handles:
                d.switch_to.window(new_handles[0])
                return True
            return d.current_url != start_url

        self.wait.until(_navigated_or_new_tab)
        self.wait.until(lambda d: self._same_site(start_host, urlparse(d.current_url).netloc))

        visible_items = self.get_visible_catalog_items()
        return {
            "start_url": start_url,
            "end_url": self.driver.current_url,
            "visible_items": visible_items,
        }
