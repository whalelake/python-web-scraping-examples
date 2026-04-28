import requests
from bs4 import BeautifulSoup
import time
import pyautogui

# 사용자 입력
keyword = pyautogui.prompt("검색어를 입력하세요")
lastpage = int(pyautogui.prompt("몇 페이지까지 크롤링 할까요"))


for i in range(1, lastpage):
    print(f"======{i}페이지=====")
    response = requests.get(f"https://search.naver.com/search.naver?where=news&sm=tab_jum&query={keyword}&start={i}")
    html = response.text
    soup = BeautifulSoup(html, 'html.parser')   
    articles = soup.select("div.info_group")
    for article in articles:
        links = article.select("a.info")
        if len(links) >=2 :
            url = links[1].attrs["href"]
            response = requests.get(url, headers={"User-Agent":"Mozilla/5.0"})
            html = response.text
            soup = BeautifulSoup(html, 'html.parser')
            # print(url)
            # print(response.url)
            # 만약 연예뉴스라면
            if "entertain" in response.url:
                title = soup.select_one(".end_tit")
                content = soup.select_one("#articeBody")
            elif "sports" in response.url:
                title = soup.select_one("h4.title")
                content = soup.select_one("#newsEndContents")
                #본문 내용안에 불필요한 div, p 삭제
                divs = content.select("div")
                for div in divs:
                    div.decompose()
                paragraphs = content.select("p")
                for p in paragraphs:
                    p.decompose() 
            else:
                title = soup.select_one("#title_area")
                content = soup.select_one("#newsct_article")
            print("======링크=====\n",url)
            print("======제목=====\n",title.text.strip())
            print("======본문=====\n",content.text.strip())
            time.sleep(0.3)