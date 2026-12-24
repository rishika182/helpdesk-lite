"""Browser test. Needs Google Chrome installed."""
import threading
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from werkzeug.serving import make_server
from api import app

@pytest.fixture
def url(tmp_path):
    app.config["DB"] = str(tmp_path / "ui.db")
    server = make_server("127.0.0.1", 0, app)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()

def test_add_ticket_from_page(url):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    try:
        driver.get(url)
        driver.find_element(By.ID, "title").send_keys("Printer offline")
        driver.find_element(By.CSS_SELECTOR, "button").click()
        WebDriverWait(driver, 5).until(
            lambda d: "Printer offline" in d.find_element(By.ID, "rows").text)
    finally:
        driver.quit()
