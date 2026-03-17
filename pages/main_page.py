from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    def enter_from_address(self, address):
        self.send_keys(MainPageLocators.FROM_INPUT, address)

    def enter_to_address(self, address):
        self.send_keys(MainPageLocators.TO_INPUT, address)

    def fill_addresses(self, from_address, to_address):
        self.enter_from_address(from_address)
        self.enter_to_address(to_address)
        self.find_element(MainPageLocators.TO_INPUT).send_keys(Keys.TAB)

    def is_route_picker_visible(self):
        return self.is_visible(MainPageLocators.ROUTE_PICKER)

    def click_optimal_tab(self):
        self.click(MainPageLocators.OPTIMAL_TAB)

    def click_fast_tab(self):
        self.click(MainPageLocators.FAST_TAB)

    def click_custom_tab(self):
        custom_tab = self.find_element(MainPageLocators.CUSTOM_TAB)
        self.click_by_js(custom_tab)
        self.wait.until(lambda driver: self.get_active_tab_text() == "Свой")

    def click_taxi_type(self):
        taxi_type = self.find_present_element(MainPageLocators.TAXI_TYPE)
        self.scroll_to_element(taxi_type)
        self.click_by_js(taxi_type)

    def click_drive_type(self):
        drive_icon = self.find_present_element(MainPageLocators.DRIVE_TYPE_ICON)
        self.scroll_to_element(drive_icon)

        try:
            ActionChains(self.driver).move_to_element(drive_icon).click().perform()
        except Exception:
            try:
                drive_icon.click()
            except Exception:
                self.click_by_js(drive_icon)

        self.wait_for_visibility(MainPageLocators.BOOK_BUTTON)

    def click_call_taxi_button(self):
        self.click(MainPageLocators.CALL_TAXI_BUTTON)

    def get_active_tab_text(self):
        return self.get_text(MainPageLocators.ACTIVE_TAB)

    def get_price_text(self):
        return self.get_text(MainPageLocators.PRICE_TEXT)

    def get_duration_text(self):
        return self.get_text(MainPageLocators.DURATION_TEXT)

    def is_call_taxi_button_visible(self):
        return self.is_visible(MainPageLocators.CALL_TAXI_BUTTON)

    def is_book_button_visible(self):
        return self.is_visible(MainPageLocators.BOOK_BUTTON)

    def get_same_address_route_text(self):
        text = self.get_text(MainPageLocators.SAME_ADDRESS_ROUTE_TEXT)
        return " ".join(text.split())

    def get_route_points_count(self):
        return len(self.find_elements(MainPageLocators.MAP_ROUTE_POINTS))

    def prepare_fast_taxi_route(self, from_address, to_address):
        self.fill_addresses(from_address, to_address)
        self.click_fast_tab()

    def prepare_custom_drive_route(self, from_address, to_address):
        self.fill_addresses(from_address, to_address)
        self.click_custom_tab()
        self.click_drive_type()

    def open_taxi_order_form(self, from_address, to_address):
        self.prepare_fast_taxi_route(from_address, to_address)
        self.click_call_taxi_button()