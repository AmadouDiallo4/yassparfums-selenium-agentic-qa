import os
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver(request):
    """Initialise le navigateur Chrome pour chaque test et le ferme en fin d'execution"""
    options = Options()
    #
    headless = os.getenv("HEADLESS", "False").lower() in ("true", "1", "yes")
    
    if headless:
        options.add_argument("--headless=new")
    else:
        options.add_argument("--start-maximized")

    if os.name == "nt":  # Windows
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--no-sandbox")
    else:  # macOS or Linux
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-gpu")


    env_vars = ("LD_LIBRARY_PATH", "GIO_MODULE_DIR")
    env_backup = {k: os.environ.get(k) for k in env_vars}

    if os.name != "nt":  # macOS or Linux
        os.environ.pop("LD_LIBRARY_PATH", None)
        os.environ["GIO_MODULE_DIR"] = "/dev/null"
    
    browser = None
    
    try:
        browser = webdriver.Chrome(options=options)
        browser.implicitly_wait(0)
        yield browser
    finally:
        if browser is not None:
            browser.quit()
        for k, v in env_backup.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    
    """
    elif os.name == "posix":  # macOS or Linux
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    yield browser
    """
    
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