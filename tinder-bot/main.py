from src.tinder_bot import TinderBot

PROFILE_PATH = r"C:\ScrapingProfiles\TinderProfile"
SWIPE_XPATH = '//*[@id="main-content"]/div[1]/div/div/div/div[1]/div/div/div[4]/div/div[4]/button'

bot = TinderBot(profile_path=PROFILE_PATH)
bot.open_tinder()
bot.auto_swipe(xpath=SWIPE_XPATH)

input("Presioná Enter para cerrar el navegador...")
bot.close()













# import undetected_chromedriver as uc
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from time import sleep
#
# options = uc.ChromeOptions()
# options.add_argument("--start-maximized")
# options.add_argument("--user-data-dir=C:\\ScrapingProfiles\\TinderProfile")
# options.add_argument("--profile-directory=Default")
# options.add_argument("--disable-blink-features=AutomationControlled")
#
# driver = uc.Chrome(options=options)
# driver.get("https://tinder.com")
#
# sleep(10)
# next_btn = driver.find_element(By.XPATH, '//*[@id="main-content"]/div[1]/div/div/div/div[1]/div/div/div[4]/div/div[4]/button')
# while True:
#     next_btn.click()
#     sleep(1)
#
# input("Presioná Enter para cerrar el navegador...")
# driver.quit()
#
#
