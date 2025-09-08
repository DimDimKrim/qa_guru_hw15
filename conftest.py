import pytest
from selene import browser

@pytest.fixture(params=[(1920, 1080), (1820, 1000), (1466, 968),(575, 667), (375, 667)])
def setup_browser(request):
    width, height = request.param
    browser.config.window_width = width
    browser.config.window_height = height
    if width > 800:
        yield "desktop"
    else:
        yield "mobile"

    browser.quit()


@pytest.fixture(params=[
    (1920, 1080),
    (1440, 900),
    (1366, 768),
    (1280, 768)
])
def desktop_browser_size(request):
    width, height = request.param
    browser.config.window_width = width
    browser.config.window_height = height
    yield
    browser.quit()


@pytest.fixture(params=[
    (800, 600),
    (800, 480)])
def mobile_browser_size(request):
    width, height = request.param
    browser.config.window_width = width
    browser.config.window_height = height
    yield
    browser.quit()