from locators.taxi_order_locators import TaxiOrderLocators
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):
    def is_tariff_picker_visible(self):
        return self.is_visible(TaxiOrderLocators.TARIFF_PICKER)

    def get_tariffs_count(self):
        return len(self.find_elements(TaxiOrderLocators.TARIFF_CARDS))

    def get_active_tariffs_count(self):
        return len(self.find_elements(TaxiOrderLocators.ACTIVE_TARIFF_CARD))

    def click_tariff_by_title(self, title):
        self.click(TaxiOrderLocators.tariff_card_by_title(title))

    def hover_info_button_by_title(self, title):
        info_button = self.find_present_element(TaxiOrderLocators.tariff_info_button_by_title(title))
        self.scroll_to_element(info_button)
        self.hover_to_element_by_js(info_button)

    def get_tariff_tooltip_text_by_title(self, title):
        text = self.get_text(TaxiOrderLocators.tariff_tooltip_by_title(title))
        return " ".join(text.split())

    def get_tariff_price_by_title(self, title):
        text = self.get_text(TaxiOrderLocators.tariff_price_by_title(title))
        return " ".join(text.split())

    def is_phone_field_visible(self):
        return self.is_visible(TaxiOrderLocators.PHONE_FIELD)

    def is_payment_field_visible(self):
        return self.is_visible(TaxiOrderLocators.PAYMENT_FIELD)

    def is_comment_field_visible(self):
        return self.is_visible(TaxiOrderLocators.COMMENT_FIELD)

    def is_requirements_block_visible(self):
        return self.is_visible(TaxiOrderLocators.REQUIREMENTS_BLOCK)

    def is_laptop_table_checkbox_visible(self):
        return self.is_visible(TaxiOrderLocators.LAPTOP_TABLE_CHECKBOX)

    def is_order_button_visible(self):
        return self.is_visible(TaxiOrderLocators.ORDER_BUTTON)

    def enable_laptop_table_checkbox(self):
        checkbox = self.find_present_element(TaxiOrderLocators.LAPTOP_TABLE_CHECKBOX)
        self.click_by_js(checkbox)

    def click_order_button(self):
        self.click(TaxiOrderLocators.ORDER_BUTTON)

    def is_order_modal_visible(self):
        return self.is_visible(TaxiOrderLocators.ORDER_MODAL)

    def get_order_header_title(self):
        return self.get_text(TaxiOrderLocators.ORDER_HEADER_TITLE)

    def is_order_timer_visible(self):
        return self.is_visible(TaxiOrderLocators.ORDER_TIMER)

    def click_details_button(self):
        self.click(TaxiOrderLocators.DETAILS_BUTTON)

    def click_cancel_button(self):
        self.click(TaxiOrderLocators.CANCEL_BUTTON)

    def is_order_details_visible(self):
        return self.is_visible(TaxiOrderLocators.ORDER_DETAILS)

    def get_pickup_address(self):
        return self.get_text(TaxiOrderLocators.PICKUP_ADDRESS)

    def get_destination_address(self):
        return self.get_text(TaxiOrderLocators.DESTINATION_ADDRESS)

    def get_payment_method_value(self):
        return self.get_text(TaxiOrderLocators.PAYMENT_METHOD_VALUE)

    def get_trip_info_cost(self):
        return " ".join(self.get_text(TaxiOrderLocators.TRIP_INFO_COST).split())

    def wait_for_arrived_order(self):
        return self.wait_for_visibility(TaxiOrderLocators.ARRIVED_ORDER_TITLE)

    def get_arrived_order_title(self):
        return self.get_text(TaxiOrderLocators.ARRIVED_ORDER_TITLE)

    def get_car_number(self):
        return self.get_text(TaxiOrderLocators.CAR_NUMBER)

    def get_driver_name(self):
        return self.get_text(TaxiOrderLocators.DRIVER_NAME)

    def get_driver_rating(self):
        return self.get_text(TaxiOrderLocators.DRIVER_RATING)

    def is_order_closed(self):
        return self.wait_for_invisibility(TaxiOrderLocators.ORDER_MODAL)