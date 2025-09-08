from selene import browser, by
from selene import be

def test_desktop(desktop_browser_size):
    browser.open('https://github.com/')
    browser.element(
        '[href="/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F&source=header-home"]').should(
        be.visible).click()


def test_mobile(mobile_browser_size):
    browser.open("https://github.com/")
    browser.element('.HeaderMenu-link.HeaderMenu-button').should(be.visible).click()