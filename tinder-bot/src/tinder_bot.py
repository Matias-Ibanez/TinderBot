import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from time import sleep

class TinderBot():
    def __init__(self, profile_path: str, profile_name: str = "Default"):
        self.options = uc.ChromeOptions()
        self.options.add_argument("--start-maximized")
        self.options.add_argument(f"--user-data-dir={profile_path}")
        self.options.add_argument(f"--profile-directory={profile_name}")
        self.options.add_argument("--disable-blink-features=AutomationControlled")
        self.driver = uc.Chrome(options=self.options)

    def open_tinder(self):
        self.driver.get("https://tinder.com")
        sleep(5)

    def auto_swipe(self, xpath: str, delay: float = 1.0):
        try:
            swipe_btn = self.driver.find_element(By.XPATH, xpath)
            while True:
                swipe_btn.click()
                sleep(delay)
        except Exception as e:
            print(f"[ERROR] {e}")

    def close(self):
        self.driver.quit()
