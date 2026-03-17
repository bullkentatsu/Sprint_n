import allure

from pages.main_page import MainPage
from utils.test_data import ADDRESS_FROM, ADDRESS_TO, SAME_ADDRESS


@allure.epic("Яндекс Маршруты")
@allure.feature("Отрисовка блока выбора маршрута")
class TestRoutePanel:
    @allure.title("Отображается блок выбора маршрута при вводе двух разных адресов")
    def test_route_picker_is_displayed_for_two_different_addresses(self, driver):
        main_page = MainPage(driver)

        main_page.fill_addresses(ADDRESS_FROM, ADDRESS_TO)

        assert main_page.is_route_picker_visible()

    @allure.title("При одинаковых адресах отображается блок маршрута с текстом 'Авто Бесплатно В пути 0 мин.'")
    def test_same_address_route_text_is_displayed(self, driver):
        main_page = MainPage(driver)

        main_page.fill_addresses(SAME_ADDRESS, SAME_ADDRESS)

        assert main_page.get_same_address_route_text() == "Авто Бесплатно В пути 0 мин."