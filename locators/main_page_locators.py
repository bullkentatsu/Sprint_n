from selenium.webdriver.common.by import By


class MainPageLocators:
    FROM_INPUT = (By.ID, "from")
    TO_INPUT = (By.ID, "to")

    ROUTE_PICKER = (By.CSS_SELECTOR, ".type-picker.shown")
    ROUTE_MODES_CONTAINER = (By.CSS_SELECTOR, ".modes-container")
    ROUTE_TYPES_CONTAINER = (By.CSS_SELECTOR, ".types-container")
    ROUTE_RESULTS_CONTAINER = (By.CSS_SELECTOR, ".results-container")

    OPTIMAL_TAB = (By.XPATH, "//div[contains(@class, 'mode') and text()='Оптимальный']")
    FAST_TAB = (By.XPATH, "//div[contains(@class, 'mode') and text()='Быстрый']")
    CUSTOM_TAB = (By.XPATH, "//div[contains(@class, 'mode') and text()='Свой']")
    ACTIVE_TAB = (By.CSS_SELECTOR, ".mode.active")

    TAXI_TYPE = (By.CSS_SELECTOR, ".type.taxi")
    DRIVE_TYPE = (By.CSS_SELECTOR, ".type.drive")
    DRIVE_TYPE_ICON = (By.CSS_SELECTOR, ".type.drive .type-icon")

    PRICE_TEXT = (By.CSS_SELECTOR, ".results-text .text")
    DURATION_TEXT = (By.CSS_SELECTOR, ".results-text .duration")

    CALL_TAXI_BUTTON = (By.XPATH, "//button[contains(@class, 'button') and text()='Вызвать такси']")
    BOOK_BUTTON = (By.XPATH, "//button[contains(@class, 'button') and text()='Забронировать']")

    SAME_ADDRESS_ROUTE_TEXT = (By.CSS_SELECTOR, ".results-text")

    MAP_ROUTE_POINTS = (By.CSS_SELECTOR, "ymaps.ymaps-2-1-79-route-pin")