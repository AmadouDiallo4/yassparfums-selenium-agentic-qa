import os
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver(request):
    """Initialise le navigateur Chrome pour chaque test et le ferme en fin d'execution"""
    options = Options()
    options.add_argument("--start-maximized")
    
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    yield browser
    
    
    #capture d'ecran automatique si le test echoue 
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        screenshot_path = f"reports/screenshots_{request.node.name}_{timestamp}.png"
        browser.save_screenshot(screenshot_path)    
    
    browser.quit()
    
    @pytest.hookimpl(hookwrapper=True, tryfirst=True)
    def pytest_runtest_makereport(item, call):
        """Expose le résultat de chaque phase du test pour la capture d'écran d'echec"""
        
        outcome = yield
        rep = outcome.get_result()
        setattr(item, f"rep_{rep.when}", rep)