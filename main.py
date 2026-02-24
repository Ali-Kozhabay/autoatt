import time

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

USERNAME = "a_kozhabay"
PASSWORD = "Zxcvasdf2007."
UPDATE_INTERVAL = 30  # time in seconds on how often to update the page
WAIT_TIME = 10  # time in seconds to wait for target element to appear, if it doesn't appear, the function will return
SHOW_UI = True  # if True, the browser instance will be open. If False, it will be headless, which requires less cpu


def try_to_attend(selenium_driver):
    wait = WebDriverWait(selenium_driver, WAIT_TIME)
    page_source = selenium_driver.page_source
    if 'Нет доступных дисциплин' in page_source:
        return

    try:
        button_divs = wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[span/span[@class='v-button-caption' and text()='Отметиться']]")
            )
        )

        for button_div in button_divs:
            if button_div is not None:
                button_div.click()
                time.sleep(1)
    except TimeoutException:
        return
    except Exception as e:
        print(e)
        try_to_attend(driver)


def main(selenuim_driver):
    selenuim_driver.get("https://wsp.kbtu.kz/RegistrationOnline")

    wait = WebDriverWait(selenuim_driver, WAIT_TIME)
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    while True:
        time.sleep(2)

        page_source = selenuim_driver.page_source or ""

        if "Жүйеге кіру" in page_source:
            print("Login page detected")
            login(selenuim_driver)
            time.sleep(5)

        try_to_attend(selenuim_driver)

        time.sleep(UPDATE_INTERVAL)
        selenuim_driver.refresh()


from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

def login(driver):
    wait = WebDriverWait(driver, WAIT_TIME)

    # --- USERNAME FIELD ---
    username_input = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "div.v-filterselect input.v-filterselect-input")
        )
    )

    ActionChains(driver).move_to_element(username_input).click().perform()
    time.sleep(0.5)

    username_input.clear()
    time.sleep(0.5)

    for char in USERNAME:
        username_input.send_keys(char)
        time.sleep(0.1)   # slow typing (IMPORTANT for Vaadin)

    time.sleep(1)
    username_input.send_keys(Keys.TAB)   # TAB instead of ENTER

    # --- PASSWORD ---
    password_input = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "input[type='password']")
        )
    )

    ActionChains(driver).move_to_element(password_input).click().perform()
    time.sleep(0.5)

    for char in PASSWORD:
        password_input.send_keys(char)
        time.sleep(0.1)

    time.sleep(1)


    # --- LOGIN BUTTON ---
    login_button = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//div[contains(@class,'v-button-primary')]")
        )
    )

    # Move mouse and click like a real user
    ActionChains(driver).move_to_element(login_button).pause(0.5).click().perform()

    print("Login button clicked with ActionChains")

    print("Login attempted")

if __name__ == "__main__":
    options = webdriver.ChromeOptions()

    # Optional headless
    if not SHOW_UI:
        options.add_argument("--headless=new")

    # 🔥 Anti-detection flags
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    # Optional stability flags
    options.add_argument("--start-maximized")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)

    # 🔥 Remove webdriver flag from navigator
    driver.execute_script("""
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined
        });
    """)

    try:
        main(driver)
    except Exception as e:
        print("ERROR:", e)
    finally:
        driver.quit()
