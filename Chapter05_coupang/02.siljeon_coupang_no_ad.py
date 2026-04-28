import requests
from bs4 import BeautifulSoup
# print("hi there")
main_url = "https://www.coupang.com/np/search?component=&q=%EA%B2%8C%EC%9D%B4%EB%B0%8D+%EB%A7%88%EC%9A%B0%EC%8A%A4&channel=user"

response = requests.get(main_url, headers={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36',
                                           "Accept-Language": "ko-KR,ko;q=0.8,en-US;q=0.5,en;q=0.3"})
# print(response)
response.raise_for_status()
html = response.text
soup = BeautifulSoup(html, 'html.parser')

links = soup.select("a.search-product-link")
for link in links:
    if len(link.select("span.ad-badge-text")) > 0:
        print("광고상품입니다.")
    else:
        sub_url = "http://www.coupang.com" + link.attrs["href"]
        # print(sub_url)
        response = requests.get(sub_url, headers={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36',
                                            "Accept-Language": "ko-KR,ko;q=0.8,en-US;q=0.5,en;q=0.3"})
        html=response.text
        soup=BeautifulSoup(html, 'html.parser')
        
        #브랜드명
        brand_name = soup.select_one("a.prod-brand-name").text.strip()
        
        #상품명
        product_name = soup.select_one("h2.prod-buy-header__title").text.strip()
        
        #가격
        product_price = soup.select_one("span.total-price > strong").text.strip()
        
        print(brand_name, product_name, product_price)
#print(links)