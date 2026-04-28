from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import os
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

# 무한 스크롤 처리
before_h = browser.execute_script("return window.scrollY")

# 무한 스크롤
scrolls = 0
max_scrolls = 100  # 테스트용으로 5회 스크롤로 제한
while scrolls < max_scrolls:
    browser.find_element(By.CSS_SELECTOR, "body").send_keys(Keys.END)
    time.sleep(2)
    after_h = browser.execute_script("return window.scrollY")
    if after_h == before_h:
        break
    before_h = after_h
    scrolls += 1

images = browser.find_elements(By.CSS_SELECTOR, ".rg_i.Q4LuWd")

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)"# Chrome/58.0.3029.110 Safari/537.3"
}

for i, img in enumerate(images, 1):
    try:
        browser.execute_script("arguments[0].click();", img)
        time.sleep(2)
        
        if i == 1:
            target = browser.find_elements(By.CSS_SELECTOR, "img.sFlh5c")[0]
        else:
            target = browser.find_elements(By.CSS_SELECTOR, "img.sFlh5c")[1]

        img_src = target.get_attribute('src')
        
        # 이미지 다운로드
        response = requests.get(img_src, headers=headers)
        with open(f"crawling/Chapter07_google_image/cat/{i}.jpg", 'wb') as f:
            f.write(response.content)
            
    except Exception as e:
        print(f"Error downloading image {i}: {e}")
        continue

browser.quit()





