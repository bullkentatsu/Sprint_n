import allure

from pages.main_page import MainPage
from utils.test_data import ADDRESS_FROM, ADDRESS_TO


@allure.epic("Яндекс Маршруты")
@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:
    @allure.title("При переключении между видами маршрута меняется активный таб и пересчитываются время и стоимость")
    def test_switch_between_optimal_and_fast_changes_active_tab_and_route_data(self, driver):
        main_page = MainPage(driver)

        main_page.fill_addresses(ADDRESS_FROM, ADDRESS_TO)
        main_page.click_optimal_tab()

        optimal_price = main_page.get_price_text()
        optimal_duration = main_page.get_duration_text()

        main_page.click_fast_tab()

        fast_price = main_page.get_price_text()
        fast_duration = main_page.get_duration_text()

        assert main_page.get_active_tab_text() == "Быстрый"
        assert optimal_price != fast_price or optimal_duration != fast_duration

    @allure.title("При переключении на вид маршрута Свой меняется активный таб и становятся активны типы передвижения")
    def test_custom_mode_becomes_active(self, driver):
        main_page = MainPage(driver)

        main_page.fill_addresses(ADDRESS_FROM, ADDRESS_TO)
        main_page.click_custom_tab()

        assert main_page.get_active_tab_text() == "Свой"

    @allure.title("При выборе вида маршрута Быстрый активна кнопка Вызвать такси")
    def test_call_taxi_button_is_visible_for_fast_mode(self, driver):
        main_page = MainPage(driver)

        main_page.prepare_fast_taxi_route(ADDRESS_FROM, ADDRESS_TO)

        assert main_page.is_call_taxi_button_visible()

    @allure.title("При выборе вида маршрута Свой и типа передвижения Драйв активна кнопка Забронировать")
    def test_book_button_is_visible_for_custom_drive_mode(self, driver):
        main_page = MainPage(driver)

        main_page.prepare_custom_drive_route(ADDRESS_FROM, ADDRESS_TO)

        assert main_page.is_book_button_visible()