import os
import socket
import subprocess
import sys
import time
from urllib.request import urlopen

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def browser_page(tmp_path):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    url = f"http://127.0.0.1:{port}"
    env = os.environ | {"PORT": str(port), "BOOKINGS_FILE": str(tmp_path / "data.json")}
    process = subprocess.Popen([sys.executable, "app.py"], env=env)
    try:
        for _ in range(100):
            try:
                with urlopen(url, timeout=1):
                    break
            except OSError:
                time.sleep(0.05)
        else:
            pytest.fail("Server did not start")
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page()
            page.goto(url)
            yield page
            browser.close()
    finally:
        process.terminate()
        process.wait(timeout=5)


def fill(page):
    page.locator('[name="name"]').fill("Alex")
    page.locator('[name="day"]').fill("2027-01-01")


@pytest.mark.e2e
def test_create_and_cancel(browser_page):
    from playwright.sync_api import expect

    fill(browser_page)
    browser_page.get_by_text("Забронировать", exact=True).click()
    expect(browser_page.locator("#message")).to_contain_text("2000")
    browser_page.get_by_text("Отменить", exact=True).click()
    expect(browser_page.locator("#items")).to_contain_text("cancelled")


@pytest.mark.e2e
def test_invalid_time(browser_page):
    from playwright.sync_api import expect

    fill(browser_page)
    browser_page.locator('[name="start"]').fill("18")
    browser_page.get_by_text("Забронировать", exact=True).click()
    expect(browser_page.locator("#message")).to_contain_text("Время вне рабочего дня")
