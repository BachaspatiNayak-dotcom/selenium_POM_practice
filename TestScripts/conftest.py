from selenium.webdriver import Chrome,ChromeOptions
import pytest


opts=ChromeOptions()
opts.add_experimental_option("detach",True)
opts.add_argument('--start-maximized')


@pytest.fixture()
def setup():
    driver=Chrome(options=opts)
    driver.implicitly_wait(10)
    yield driver
    driver.close()