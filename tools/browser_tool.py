# tools/gmail_browser_tool.py

import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

load_dotenv()


def send_email_browser(to, subject, body):

    email = os.getenv("GMAIL_EMAIL")
    password = os.getenv("GMAIL_PASSWORD")

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    wait = WebDriverWait(driver, 30)

    try:
        driver.get("https://mail.google.com")

        # ===== LOGIN FLOW =====

        # Email field
        email_input = wait.until(
            EC.presence_of_element_located((By.ID, "identifierId"))
        )
        email_input.send_keys(email)
        email_input.send_keys(Keys.ENTER)

        time.sleep(3)

        # Password field
        password_input = wait.until(
            EC.presence_of_element_located((By.NAME, "Passwd"))
        )
        password_input.send_keys(password)
        password_input.send_keys(Keys.ENTER)

        time.sleep(5)

        # ===== AFTER LOGIN =====

        # Compose button (more stable selector)
        compose = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div[gh='cm']"))
        )
        compose.click()

        # Fill To
        to_field = wait.until(
            EC.presence_of_element_located((By.NAME, "to"))
        )
        to_field.send_keys(to)

        # Subject
        subject_field = driver.find_element(By.NAME, "subjectbox")
        subject_field.send_keys(subject)

        # Body
        body_field = driver.find_element(
            By.XPATH, "//div[@aria-label='Message Body']"
        )
        body_field.send_keys(body)

        time.sleep(2)

        # Send (Mac)
        body_field.send_keys(Keys.COMMAND + Keys.ENTER)

        time.sleep(3)

        return "✅ Email sent automatically after login!"

    except Exception as e:
        return f"❌ Auto-login email failed: {str(e)}"

    finally:
        time.sleep(5)
        driver.quit()