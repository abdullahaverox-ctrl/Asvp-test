import pytest
import time
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

@pytest.mark.order(1)
def test_beep_full_flow():
    # Setup Firefox options
    options = FirefoxOptions()
    options.set_preference("dom.webnotifications.enabled", False)
    driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=options)
    wait = WebDriverWait(driver, 20)

    try:
        driver.get("https://im.beep.gov.pk/#/login")
        driver.maximize_window()
        print("✅ Opened wa.beep.gov.pk login page.")

        wait.until(EC.presence_of_element_located((By.ID, "mx_LoginForm_username"))).send_keys("test6")
        print("✅ Entered Username.")

        wait.until(EC.presence_of_element_located((By.ID, "mx_LoginForm_password"))).send_keys("12345678")
        print("✅ Entered Password.")

        wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="matrixchat"]/div/div/div[2]/main/div[2]/form/input'))).click()
        print("✅ Clicked Sign In.")

        wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='button' and contains(text(),'Proceed with reset')]"))).click()
        print("✅ Clicked 'Proceed with reset'.")

        wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="mx_Dialog_StaticContainer"]/div/div[1]/div/div[2]/div[2]/form/div[2]/span/button[1]'))).click()
        print("✅ Clicked first 'Cancel'.")

        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@class='danger' and text()='Cancel']"))).click()
        print("✅ Clicked second 'Cancel'.")

        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Later']"))).click()
        print("✅ Clicked 'Later'.")

        wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='button' and @aria-label='Start chat']"))).click()
        print("✅ Clicked 'Create New Chat'.")

        search_box = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text' and @autocomplete='off']")))
        search_box.send_keys("test7")
        print("✅ Typed username 'test7'.")

        wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="mx_Dialog_StaticContainer"]/div/div[1]/div/div[2]/div[2]/div[3]/div[1]/div[1]/span[2]/div[1]'))).click()
        print("✅ Clicked on 'Abdullah Ju1  tt'.")

        wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='button' and text()='Go']"))).click()
        print("✅ Clicked 'Go' button.")

        wait.until(EC.url_contains('/room/'))
        print("✅ Navigated to Direct Chat Room.")

        chat_box = wait.until(EC.presence_of_element_located((By.XPATH, "//div[@contenteditable='true' and @role='textbox']")))
        chat_box.send_keys("hiii i am abdullah jutt")
        chat_box.send_keys(Keys.ENTER)
        print("✅ Sent first message.")

        print("⏳ Waiting for opponent to accept invitation...")
        try:
            WebDriverWait(driver, 120).until(
                EC.invisibility_of_element_located((By.XPATH, "//div[contains(text(),'waiting for opponent')]"))
            )
            print("✅ Opponent accepted the invitation!")
        except TimeoutException:
            print("⚠️ Opponent did not accept within 2 minutes.")

        time.sleep(10)
        chat_box.send_keys("hiii hi my friend i am ready to chat more")
        chat_box.send_keys(Keys.ENTER)
        print("✅ Sent second message.")

        wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="matrixchat"]/div[1]/div/div[3]/div/div/div/header/button[3]'))).click()
        print("✅ Call initiated.")

        try:
            ok_btn = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="main-container"]/div/div/div[5]/div/div/div/button'))
            )
            ok_btn.click()
            print("✅ Clicked OK alert.")
        except TimeoutException:
            print("⚠️ No OK alert appeared.")

        time.sleep(30)
        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='ZegoRoomLeaveButton']"))).click()
        print("✅ Clicked End Call.")

        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space(text())='Confirm']"))).click()
        print("✅ Confirmed call end.")

        time.sleep(15)

        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='matrixchat']/div[1]/div/div[3]/div/div/div/header/button[4]"))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='room-summary-panel']/div[2]/div[2]/button[9]"))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='mx_Dialog_Container']/div/div[1]/div/div[2]/div[3]/span/button[2]"))).click()
        print("✅ Successfully left the room.")

        print("🔄 Refreshing the page...")
        driver.refresh()
        time.sleep(8)

        search_box = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text' and @autocomplete='off']")))
        search_box.clear()
        search_box.send_keys("Averox")
        print("✅ Searched group Averox.")

        wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='mx_SpotlightDialog_button_result_!cONvkdpJSPboybFIZc:ms.beep.gov.pk']"))).click()
        print("✅ Group opened.")

        group_chat_box = wait.until(EC.presence_of_element_located((By.XPATH, "//*[@id='matrixchat']/div[1]/div/div[3]/div/div/div/div[3]/div/div/div[2]/div/div[2]/div")))
        group_chat_box.send_keys("hiiiii , i hope all of you are fine")
        group_chat_box.send_keys(Keys.ENTER)
        print("✅ Sent message to group.")

        time.sleep(20)

    finally:
        driver.quit()
        print("✅ Browser closed. Full flow success!")
