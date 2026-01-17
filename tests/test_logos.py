import allure

from selenium.webdriver.support.ui import WebDriverWait

from pages.main_page import MainPage
from data.urls import BASE_URL, DZEN_DOMAIN


@allure.feature("Logos")
class TestLogos:
    def test_scooter_logo_returns_to_main(self, driver):
        page = MainPage(driver)
        page.open()
        page.accept_cookies_if_present()

        page.click_order_top()
        page.click_scooter_logo()

        assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")

    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        page = MainPage(driver)
        page.open()
        page.accept_cookies_if_present()

        handles_before = driver.window_handles[:]
        page.click_yandex_logo()
        page.switch_to_new_window(handles_before)

        WebDriverWait(driver, 10).until(lambda d: DZEN_DOMAIN in d.current_url)
        assert DZEN_DOMAIN in driver.current_url

        driver.close()
        driver.switch_to.window(handles_before[0])
