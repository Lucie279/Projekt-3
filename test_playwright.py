# PROJEKT 3 - Testování webu Masarykovy univerzity pomocí Playwright
# Lucie Mendlíková, Testing Akademie 2.12.2025

import pytest
import re
from playwright.sync_api import Page, expect

BASE_URL = "https://www.muni.cz"

# Zavření cookie lišty (pokud je vidět)
def close_cookies(page: Page):
    try:
        button = page.get_by_role("button", name="Povolit vše")
        if button.is_visible():
            button.click()
    except:
        pass  


# 1) Test titulku hlavní stránky
def test_homepage_title(page: Page):
    page.goto(BASE_URL)
    close_cookies(page)

    # Ověření titulku 
    expect(page).to_have_title(re.compile("Masarykova univerzita"))


# 2) Test vyhledávání výrazu "studium"
def test_search_functionality(page: Page):
    page.goto(BASE_URL)
    close_cookies(page)

    # Zadání výrazu do vyhledávacího pole
    search_input = page.locator("#search")

    search_input.fill("studium")
    search_input.press("Enter")

    # Čekání na výsledky
    page.wait_for_selector("main")

    # Ověření, že obsah stránky obsahuje hledaný výraz
    expect(page.locator("main")).to_contain_text("studium")


# 3) Test přepnutí na angličtinu
def test_switch_language(page: Page):
    page.goto(BASE_URL)
    close_cookies(page)

    # Otevření jazykového menu
    page.click("p.menu-lang__selected")

    # Kliknout na odkaz "English"
    page.click("a[lang='en']")

    # Ověřit URL
    expect(page).to_have_url("https://www.muni.cz/en")
