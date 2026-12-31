from urllib.parse import urlparse

import pytest
from config.settings import BASE_URL
from pages.home_page import HomePage

@pytest.mark.smoke
def test_TC_YASS_001_home_loads_with_title(driver):
    """
    Test ID: TC_YASS_001
    US: US_YASS_001
    AC: AC01
    """
    page = HomePage(driver)
    page.open(BASE_URL)

    title = page.get_title()
    assert title, "Le titre de la page d'accueil est vide."
    assert any(k in title.lower() for k in ("yass", "parfum", "parfums")), \
        f"Titre non cohérent: '{title}'"

    category_link = page.find_category_link()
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

@pytest.mark.smoke
def test_TC_YASS_001_02_category_links_visible_and_clickable(driver):
    page = HomePage(driver)
    page.open(BASE_URL)

    link = page.find_category_link()
    assert link is not None, "Aucun lien de catégorie visible/cliquable trouvé via NAV_LINKS + find_category_link."

    page.wait_link_clickable(link)

    href = (link.get_attribute("href") or "").strip()
    assert href, "Le lien catégorie ne contient pas d'URL."
    assert not href.startswith(("#", "mailto:", "tel:")), "Le lien catégorie n'est pas une navigation catalogue."
    assert page._same_site(
        urlparse(driver.current_url).netloc,
        urlparse(href).netloc or urlparse(driver.current_url).netloc,
    ), "Le lien catégorie pointe hors domaine attendu."

@pytest.mark.regression
def test_TC_YASS_001_03_category_click_redirects_to_listing_with_items(driver):
    page = HomePage(driver)
    page.open(BASE_URL)

    link = page.find_category_link()
    assert link is not None, "Précondition AC03 non satisfaite : aucun lien catégorie trouvé."

    result = page.click_category_and_wait_listing(link)

    assert result["end_url"] != result["start_url"], "Aucune navigation détectée après clic catégorie."
    assert len(result["visible_items"]) > 0, "Aucun élément de catalogue visible détecté sur la page catégorie."