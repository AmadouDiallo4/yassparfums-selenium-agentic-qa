import os
from dotenv import load_dotenv

load_dotenv()


BASE_URL = os.getenv("BASE_URL", "https://yassparfums.com/")
BROWSER = os.getenv("BROWSER", "chrome").lower()
EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", 15))
