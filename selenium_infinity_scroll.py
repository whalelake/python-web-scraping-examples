import time
import sys 
import os 
import csv

import pandas as pd
import numpy as np

from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
import chromedriver_autoinstaller
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

import warnings
warnings.filterwarnings('ignore')

from selenium import webdriver # webdriver를 이용해 해당 브라우저를 열기 위해
from selenium.webdriver import ActionChains # 일련의 작업들을(ex.아이디 입력, 비밀번호 입력, 로그인 버튼 클릭...) 연속적으로 실행할 수 있게 하기 위해
from selenium.webdriver.common.keys import Keys # 키보드 입력을 할 수 있게 하기 위해
from selenium.webdriver.common.by import By # html요소 탐색을 할 수 있게 하기 위해
from selenium.webdriver.support.ui import WebDriverWait # 브라우저의 응답을 기다릴 수 있게 하기 위해
from selenium.webdriver.support import expected_conditions as EC # html요소의 상태를 체크할 수 있게 하기 위해
# 이 외에도 필요한 모듈이 있다면 따로 호출해준다.

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

path = "./chromedriver"
service = Service(path)
browser = webdriver.Chrome(service=service, options=chrome_options)

# 웹페이지 해당 주소 이동
browser.get("https://shopping.naver.com/home")
browser.implicitly_wait(10)
#shortcutArea > ul > li:nth-child(4) > a


#쇼핑메뉴 클릭
# browser.find_element(By.CSS_SELECTOR, "#shortcutArea > ul > li:nth-child(4) > a").click()
# time.sleep(2)

#gnb-gnb > div._gnb_header_area_150KE > div > div._gnbLogo_gnb_logo_3eIAf > div > div._gnbSearch_gnb_search_3O1L2 > form > div._gnbSearch_inner_2Zksb > div._searchInput_search_input_QXUFf > input
#input._searchInput_search_input_QXUFf
#gnb-gnb > div._gnb_header_area_150KE > div > div._gnbLogo_gnb_logo_3eIAf > div > div._gnbSearch_gnb_search_3O1L2 > form > div._gnbSearch_inner_2Zksb > div > input
#gnb-gnb > div._gnb_header_area_150KE > div > div._gnbLogo_gnb_logo_3eIAf > div > div._gnbSearch_gnb_search_3O1L2 > form > div._gnbSearch_inner_2Zksb > div > input
#gnb-gnb > div._gnb_header_area_150KE > div > div._gnbLogo_gnb_logo_3eIAf > div > div._gnbSearch_gnb_search_3O1L2 > form > div._gnbSearch_inner_2Zksb > div > input

#검색창 클릭
#search = browser.find_element(By.CSS_SELECTOR, '#gnb-gnb > div._gnb_header_area_150KE > div > div._gnbLogo_gnb_logo_3eIAf > div > div._gnbSearch_gnb_search_3O1L2 > form > div._gnbSearch_inner_2Zksb > div > input')
search = browser.find_element(By.CSS_SELECTOR, 'input._searchInput_search_text_3CUDs')
search.click()

#검색어 입력
search.send_keys("갤럭시 폴드3")
search.send_keys(Keys.ENTER)

#스크롤 전 높이
before_h = browser.execute_script("return window.scrollY")

#무한 스크롤
while True:
    #맨 아래로 스크롤 내린다.
    browser.find_element(By.CSS_SELECTOR, 'body').send_keys(Keys.END)
    
    # 스크롤 사이 페이딩 로딩 시간
    time.sleep(1)
    
    # 스크롤 후 높이
    after_h = browser.execute_script("return window.scrollY")
    
    if after_h == before_h:
        break
    before_h = after_h

# 파일 생성
f = open(r"crawling/naver_crawling_data.csv", 'w', encoding='CP949', newline='')
csvWriter = csv.writer(f)

# 상품정보 div
items = browser.find_elements(By.CSS_SELECTOR, '.product_info_area__xxCTi')

for item in items:
    name = item.find_element(By.CSS_SELECTOR, '.product_title__Mmw2K').text
    price = item.find_element(By.CSS_SELECTOR, '.product_price_area__eTg7I').text
    link = item.find_element(By.CSS_SELECTOR, '.product_title__Mmw2K > a').get_attribute('href')
    print(name, price, link)
    csvWriter.writerow([name, price, link])

f.close()
