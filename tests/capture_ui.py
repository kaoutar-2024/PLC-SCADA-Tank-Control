"""Capture the actual Streamlit simulation after interacting with its controls."""
from pathlib import Path
from playwright.sync_api import sync_playwright

Path("results").mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    page.goto("http://127.0.0.1:8501")
    page.get_by_role("heading", name="Virtual tank supervision").wait_for(timeout=60000)
    for _ in range(8):
        page.get_by_role("button", name="Advance simulation").click()
        page.wait_for_timeout(900)
    page.screenshot(path="results/tank-ui.png", full_page=True)
    browser.close()
