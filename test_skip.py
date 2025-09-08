import pytest
from selene import browser
from selene import be

def test_desktop(setup_browser):
    if setup_browser != "desktop":
        pytest.skip("Пропуск теста по размеру окна (Mobile)")
    browser.open("https://github.com/")
    browser.element('[href="/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F&source=header-home"]').should(be.visible).click()


def test_mobile(setup_browser):
    if setup_browser != "mobile":
        pytest.skip("Пропуск теста по размеру окна (Desktop)")
    browser.open("https://github.com/")
    browser.element('.HeaderMenu-link.HeaderMenu-button').should(be.visible).click()


def test_value(setup_browser):
    print(f"Значение фикстуры setup_browser: {setup_browser}")