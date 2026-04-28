from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

path = "./chromedriver"
service = Service(path)
url = "https://map.naver.com/p?c=15.00,0,0,0,dh"
browser = webdriver.Chrome(service=service)
browser.implicitly_wait(10)
browser.maximize_window()
browser.get(url)

#검색창 입력
search = browser.find_element(By.CSS_SELECTOR, "input.input_search")
search.click()
time.sleep(1)
search.send_keys("강남역 맛집")
time.sleep(1)
search.send_keys(Keys.ENTER)
time.sleep(2)

#iframe 안으로 들어가기
browser.switch_to.frame('searchIframe')
#iframe 밖으로 나오기
#brower.switch_to.default_content()

names = browser.find_elements(By.CSS_SELECTOR, "span.place_bluelink")
for name in names:
    print(name.text)