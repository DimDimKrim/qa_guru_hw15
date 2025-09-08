import pytest
from selene import browser
from selene import be

@pytest.mark.parametrize("desktop_browser_size", [(1920, 1080)], indirect=True)
def test_desktop_indirect(desktop_browser_size):
    browser.open("https://github.com/")
    browser.element(
        '[href="/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F&source=header-home"]').should(
        be.visible).click()

@pytest.mark.parametrize("mobile_browser_size", [(800, 600)], indirect=True)
def test_mobile_indirect(mobile_browser_size):
    browser.open("https://github.com/")
    browser.element('.HeaderMenu-link.HeaderMenu-button').should(be.visible).click()