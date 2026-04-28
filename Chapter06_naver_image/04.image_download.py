from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import os
import urllib.request
import pyautogui

keyword = pyautogui.prompt("검색어를 입력하세요")
# crawling/Chapter06_naver_image
if not os.path.exists(f'crawling/Chapter06_naver_image/{keyword}'):
    os.mkdir(f"crawling/Chapter06_naver_image/{keyword}")


path = "./chromedriver"
service = Service(path)
url = f"https://search.naver.com/search.naver?where=image&sm=tab_jum&query={keyword}"
browser = webdriver.Chrome(service=service)
browser.implicitly_wait(10)
browser.maximize_window()
browser.get(url)

#무한 스크롤 처리
# 스크롤 전 높이
before_h = browser.execute_script("return window.scrollY")

# 무한 스크롤
while True:
    # 맨 아래로 스크롤을 내란다.
    browser.find_element(By.CSS_SELECTOR, "body").send_keys(Keys.END)
    
    # 스크롤 사이 페이지 로딩 시간
    time.sleep(5)
    
    # 스크롤 후 높이
    after_h = browser.execute_script("return window.scrollY")
    
    if after_h == before_h:
        break
    before_h = after_h

#이미지 태그 추출
images = browser.find_elements(By.CSS_SELECTOR, "._image._listImage")

for i, img in enumerate(images, 1):
    img_src = img.get_attribute('src')
    urllib.request.urlretrieve(img_src, f"crawling/Chapter06_naver_image/{keyword}/" + str(i) + ".jpg")
    print(i, img_src)
    