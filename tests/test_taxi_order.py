import allure
import pytest

from pages.main_page import MainPage
from pages.taxi_order_page import TaxiOrderPage
from utils.test_data import ADDRESS_FROM, ADDRESS_TO, TAXI_TARIFFS


@allure.epic("Яндекс Маршруты")
@allure.feature("Заказ тарифа Такси")
class TestTaxiOrder:
    @allure.title("Открывается форма заказа со всеми 6 тарифами, один из них активный")
    def test_taxi_order_form_contains_six_tariffs_and_one_active_tariff(self, driver):
        main_page = MainPage(driver)
        taxi_order_page = TaxiOrderPage(driver)

        main_page.open_taxi_order_form(ADDRESS_FROM, ADDRESS_TO)

        assert taxi_order_page.is_tariff_picker_visible()
        assert taxi_order_page.get_tariffs_count() == 6
        assert taxi_order_page.get_active_tariffs_count() == 1

    @allure.title("При наведении на иконку i отображается описание тарифа по ТЗ")
    @pytest.mark.xfail(reason="Баг: описание тарифов в tooltip не соответствует ТЗ")
    def test_tariff_tooltips_match_expected_text(self, driver):
        main_page = MainPage(driver)
        taxi_order_page = TaxiOrderPage(driver)

        main_page.open_taxi_order_form(ADDRESS_FROM, ADDRESS_TO)

        for tariff_title, expected_description in TAXI_TARIFFS.items():
            taxi_order_page.hover_info_button_by_title(tariff_title)
            actual_tooltip_text = taxi_order_page.get_tariff_tooltip_text_by_title(tariff_title)

            assert expected_description in actual_tooltip_text

    @allure.title("Под тарифами отображается блок с полями Телефон, Способ оплаты, Комментарий водителю, Требования к заказу")
    def test_taxi_order_form_fields_are_displayed(self, driver):
        main_page = MainPage(driver)
        taxi_order_page = TaxiOrderPage(driver)

        main_page.open_taxi_order_form(ADDRESS_FROM, ADDRESS_TO)

        assert taxi_order_page.is_phone_field_visible()
        assert taxi_order_page.is_payment_field_visible()
        assert taxi_order_page.is_comment_field_visible()
        assert taxi_order_page.is_requirements_block_visible()

    @allure.title("Полный флоу заказа такси: ожидание машины, детали заказа, завершенный заказ, отмена")
    @pytest.mark.xfail(reason="Баг: кнопка 'Отменить' не закрывает окно заказа")
    def test_full_taxi_order_flow(self, driver):
        main_page = MainPage(driver)
        taxi_order_page = TaxiOrderPage(driver)

        main_page.open_taxi_order_form(ADDRESS_FROM, ADDRESS_TO)

        selected_tariff_price = taxi_order_page.get_tariff_price_by_title("Рабочий")
        taxi_order_page.click_tariff_by_title("Рабочий")
        taxi_order_page.enable_laptop_table_checkbox()
        taxi_order_page.click_order_button()

        assert taxi_order_page.is_order_modal_visible()
        assert taxi_order_page.get_order_header_title() == "Поиск машины"
        assert taxi_order_page.is_order_timer_visible()

        taxi_order_page.click_details_button()

        assert taxi_order_page.is_order_details_visible()
        assert taxi_order_page.get_pickup_address() == ADDRESS_FROM
        assert taxi_order_page.get_destination_address() == ADDRESS_TO
        assert taxi_order_page.get_trip_info_cost() == selected_tariff_price

        taxi_order_page.wait_for_arrived_order()

        assert "мин. и приедет" in taxi_order_page.get_arrived_order_title()
        assert taxi_order_page.get_car_number() != ""
        assert taxi_order_page.get_driver_name() != ""
        assert taxi_order_page.get_driver_rating() != ""

        taxi_order_page.click_cancel_button()

        assert taxi_order_page.is_order_closed()