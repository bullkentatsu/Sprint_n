import allure

from pages.main_page import MainPage
from utils.test_data import ADDRESS_FROM, ADDRESS_TO


@allure.epic("Яндекс Маршруты")
@allure.feature("Отрисовка маршрута")
class TestRouteRendering:
    @allure.title("На карте отображаются две точки начала и конца маршрута")
    def test_route_points_are_displayed_for_two_different_addresses(self, driver):
        main_page = MainPage(driver)

        main_page.fill_addresses(ADDRESS_FROM, ADDRESS_TO)

        assert main_page.get_route_points_count() == 2