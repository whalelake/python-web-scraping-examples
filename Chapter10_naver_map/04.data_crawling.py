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

# names = browser.find_elements(By.CSS_SELECTOR, "span.place_bluelink")
# for name in names:
#     print(name.text)

# iframe 안에서 스크롤 내리기
browser.find_element(By.CSS_SELECTOR, "#_pcmap_list_scroll_container").click()

# 로딩된 데이터 개수 확인
lis = browser.find_elements(By.CSS_SELECTOR, "li.UEzoS.rTjJo")
before_len = len(lis)

while True:
    #맨 아래로 스크롤 내린다.
    browser.find_element(By.CSS_SELECTOR, "body").send_keys(Keys.END)
    
    #스크롤 사이에 페이지 로딩 시간
    time.sleep(1.5)
    
    #스크롤 후 로딩된 데이터 개수 확인
    lis = browser.find_elements(By.CSS_SELECTOR, "li.UEzoS.rTjJo")
    after_len = len(lis)
    
    # print('스크롤 전 데이터 개수:', before_len, '스크롤 후 데이터 개수:', after_len)
    
    #로딩된 데이터 개수가 같다면 반복 멈충
    if before_len == after_len:
        break
    before_len = after_len

browser.implicitly_wait(0)

for li in lis:
    # print(li.find_element(By.CSS_SELECTOR, "span.h69bs.orXYY").text.split('\n')[1])
    #별점이 있는 것만 크롤링
    stars=li.find_elements(By.CSS_SELECTOR, "span.h69bs.orXYY")#.text.split('\n')[1]
    if len(stars) != 0:
        for star in stars:
            print(len(star.text.split('\n')))
            print(star.text.split('\n')[0]) 
            print(star.text.split('\n')[1]) 
    # print(len(li.find_element(By.CSS_SELECTOR, "span.h69bs.orXYY").text.split('\n')[1]))
        # stars=li.find_element(By.CSS_SELECTOR, "span.h69bs.orXYY").text.split('\n')[1]
        # print(stars)
    # if stars != "":
    #     for star in stars:
    #         print(star.text)