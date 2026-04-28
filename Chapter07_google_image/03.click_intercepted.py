from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import os
#import urllib.request
import requests

if not os.path.exists(f'crawling/Chapter07_google_image/cat'):
    os.mkdir(f"crawling/Chapter07_google_image/cat")

path = "./chromedriver"
service = Service(path)
url = "https://www.google.com/search?q=%EA%B3%A0%EC%96%91%EC%9D%B4&sca_esv=572463874&rlz=1C5GCEA_en&tbm=isch&source=lnms&sa=X&ved=2ahUKEwiX36z7xe2BAxWIgFYBHWHoBd0Q_AUoAXoECAEQAw&biw=1262&bih=718&dpr=2.2"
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
    time.sleep(2)
    
    # 스크롤 후 높이
    after_h = browser.execute_script("return window.scrollY")
    
    if after_h == before_h:
        break
    before_h = after_h

#썸네일 이미지 태그 추출
images = browser.find_elements(By.CSS_SELECTOR, ".rg_i.Q4LuWd")

# i = 1
# for img in images:
#     img_src = img.get_attribute('src')
#     print(i, img_src)
#     i = i + 1

for i, img in enumerate(images, 1):
    # 이미지를 클릭해서 큰 사이즈를 찾아요
    # 클릭하다보면 element click intercepted 에러가 나요
    # javascript를 이용해서 클릭을 직접 하도록 만들어주면 됩니다.
    browser.execute_script("arguments[0].click();", img)
    #img.click()
    time.sleep(2)
    
    # 큰 이미지 주소 추출
    if i==1:
        target = browser.find_elements(By.CSS_SELECTOR, "img.sFlh5c")[0]
    else:
        target = browser.find_elements(By.CSS_SELECTOR, "img.sFlh5c")[1]

    img_src = target.get_attribute('src')
    
    # 이미지 다운로드
    # 크롤링 하다보면 HTTP Error 403: Forbidden 에러가 발생하는 경우가 있다.
    opener = urllib.request.build_opener()
    opener.addheaders = [('User-agent', 'Mozilla/5.0')]
    urllib.request.install_opener(opener)
    urllib.request.urlretrieve(url=img_src, filename=f"crawling/Chapter07_google_image/cat/{i}.jpg")
    