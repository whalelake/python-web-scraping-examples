import time
import pyautogui
import pyperclip

import sys
import os

import pandas as pd
import numpy as np

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
import chromedriver_autoinstaller
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

import warnings
warnings.filterwarnings('ignore')

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from dotenv import load_dotenv

load_dotenv()
NAVER_ID = os.environ.get("NAVER_ID")
NAVER_PW = os.environ.get("NAVER_PW")

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

path = "./chromedriver"
service = Service(path)
driver = webdriver.Chrome(service=service, options=chrome_options)

driver.implicitly_wait(5)
driver.maximize_window()
driver.get("https://nid.naver.com/nidlogin.login?mode=form&url=https://www.naver.com/")

wait = WebDriverWait(driver, 10)
user_id = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#id")))
user_id.send_keys(NAVER_ID)
time.sleep(2)

user_pw = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#pw")))
user_pw.send_keys(NAVER_PW)
time.sleep(2)

login_btn = driver.find_element(By.CSS_SELECTOR, "#log\.login")
login_btn.click()
