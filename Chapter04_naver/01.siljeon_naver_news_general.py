import requests
from bs4 import BeautifulSoup
import time

response = requests.get("https://search.naver.com/search.naver?sm=tab_hty.top&where=news&query=%EB%8B%AC%EB%9F%AC&oquery=%EB%8B%AC%EB%9F%AC+%ED%99%98%EC%9C%A8&tqi=idaF%2Flp0JywssBQsicVssssstYs-236787&nso=so%3Ar%2Cp%3Aall%2Ca%3Aall&sort=0")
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
        content = soup.select_one("#newsct_article")
        print(content.text)
        time.sleep(0.3)