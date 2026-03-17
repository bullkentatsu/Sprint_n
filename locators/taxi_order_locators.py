from selenium.webdriver.common.by import By


class TaxiOrderLocators:
    TARIFF_PICKER = (By.CSS_SELECTOR, ".tariff-picker.shown")
    TARIFF_CARDS = (By.CSS_SELECTOR, ".tariff-cards .tcard")
    ACTIVE_TARIFF_CARD = (By.CSS_SELECTOR, ".tariff-cards .tcard.active")

    PHONE_FIELD = (By.CSS_SELECTOR, ".np-button")
    PAYMENT_FIELD = (By.CSS_SELECTOR, ".pp-button")
    COMMENT_FIELD = (By.ID, "comment")
    REQUIREMENTS_BLOCK = (By.CSS_SELECTOR, ".reqs")
    LAPTOP_TABLE_CHECKBOX = (
        By.XPATH,
        "//div[contains(@class, 'r-sw-label') and normalize-space()='Столик для ноутбука']/ancestor::div[contains(@class, 'r-type-switch')]//input[@type='checkbox']"
    )
    ORDER_BUTTON = (By.CSS_SELECTOR, ".smart-button")

    ORDER_MODAL = (By.CSS_SELECTOR, ".order.shown")
    ORDER_HEADER_TITLE = (By.CSS_SELECTOR, ".order-header-title")
    ORDER_TIMER = (By.CSS_SELECTOR, ".order-header-time")

    DETAILS_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'order-btn-group')][.//div[normalize-space()='Детали']]//button[contains(@class, 'order-button')]"
    )
    CANCEL_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'order-btn-group')][.//div[normalize-space()='Отменить']]//button[contains(@class, 'order-button')]"
    )

    ORDER_DETAILS = (By.CSS_SELECTOR, ".order-details.shown")
    PICKUP_ADDRESS = (
        By.XPATH,
        "//div[contains(@class, 'order-details-row')][.//div[normalize-space()='Адрес подачи']]//div[contains(@class, 'o-d-h')]"
    )
    DESTINATION_ADDRESS = (
        By.XPATH,
        "//div[contains(@class, 'order-details-row')][.//div[normalize-space()='Адрес назначения']]//div[contains(@class, 'o-d-h')]"
    )
    PAYMENT_METHOD_VALUE = (
        By.XPATH,
        "//div[contains(@class, 'order-details-row')][.//div[normalize-space()='Способ оплаты']]//div[contains(@class, 'o-d-h')]"
    )
    TRIP_INFO_COST = (
        By.XPATH,
        "//div[contains(@class, 'order-details-row')][.//div[normalize-space()='Еще про поездку']]//div[contains(@class, 'o-d-sh')]"
    )

    ARRIVED_ORDER_TITLE = (
        By.XPATH,
        "//div[contains(@class, 'order-header-title')][contains(., 'мин. и приедет')]"
    )
    CAR_NUMBER = (By.CSS_SELECTOR, ".order-number .number")
    DRIVER_NAME = (
        By.XPATH,
        "//div[contains(@class, 'order-btn-rating')]/following-sibling::div"
    )
    DRIVER_RATING = (By.CSS_SELECTOR, ".order-btn-rating")

    @staticmethod
    def tariff_card_by_title(title):
        return (
            By.XPATH,
            f"//div[contains(@class, 'tcard')][.//div[contains(@class, 'tcard-title') and normalize-space()='{title}']]"
        )

    @staticmethod
    def tariff_info_button_by_title(title):
        return (
            By.XPATH,
            f"//div[contains(@class, 'tcard')][.//div[contains(@class, 'tcard-title') and normalize-space()='{title}']]//button[@data-tip='true']"
        )

    @staticmethod
    def tariff_tooltip_by_title(title):
        return (
            By.XPATH,
            f"//div[contains(@class, 'tcard')][.//div[contains(@class, 'tcard-title') and normalize-space()='{title}']]//div[contains(@class, 'i-floating')]"
        )

    @staticmethod
    def tariff_price_by_title(title):
        return (
            By.XPATH,
            f"//div[contains(@class, 'tcard')][.//div[contains(@class, 'tcard-title') and normalize-space()='{title}']]//div[contains(@class, 'tcard-price')]"
        )