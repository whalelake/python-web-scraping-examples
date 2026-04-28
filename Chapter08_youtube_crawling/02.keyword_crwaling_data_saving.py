from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
from bs4 import BeautifulSoup  
import pyautogui
import openpyxl

# 검색어 입력
keyword = pyautogui.prompt("검색어를 입력하세요")

#엑셀 생성
wb=openpyxl.Workbook()
ws=wb.create_sheet(keyword)
ws.append(["번호", "제목", "조회수", "날짜"])

path = "./chromedriver"
service = Service(path)
url = f"https://www.youtube.com/results?search_query={keyword}"
browser = webdriver.Chrome(service=service)
browser.implicitly_wait(10)
browser.maximize_window()
browser.get(url)

# 7번 스크롤
scroll_count = 7

i = 1
while True:
    #맨 아래로 스크롤 내리기
    browser.find_element(By.CSS_SELECTOR, "body").send_keys(Keys.END)
    
    # 스크롤 사이에 페이지 로딩 시간
    time.sleep(2)
    
    if i == scroll_count:
        break
    i += 1
    
# Selenium - BeautifulSoup 연동
html = browser.page_source
soup = BeautifulSoup(html, 'html.parser')
infos = soup.select("div.text-wrapper")

for j, info in enumerate(infos,1):
    # 원하는 정보 가져오기
    # 제목 
    title =info.select_one("a#video-title").text
    
    try :
        # 조회수
        views = info.select_one("div#metadata-line > span:nth-of-type(1)").text
        
        # 날짜
        date = info.select_one("div#metadata-line > span:nth-of-type(2)").text
    except:
        views = "조회수 없음"
        date = "날짜 없음"
    
    print(title, views, date)
    ws.append([j, title, views, date])
    
wb.save(f'crawling/Chapter08_youtube_crawling/{keyword}.xlsx')
