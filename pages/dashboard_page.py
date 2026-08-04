from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class DashboardPage(BasePage):

    TITLE = (By.CLASS_NAME, "title")

    def is_loaded(self):
        return self.is_visible(self.TITLE)

    def get_title(self):
        return self.get_text(self.TITLE)