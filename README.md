# Python 웹 크롤링 예제 모음

Selenium과 BeautifulSoup을 활용한 실전 웹 크롤링 예제 모음입니다.  
네이버, 쿠팡, 구글, 유튜브 등 주요 사이트별 크롤링 패턴을 단계적으로 학습할 수 있습니다.

## 목차

| 챕터 | 대상 | 주요 내용 |
|------|------|----------|
| Chapter04 | 네이버 뉴스 | 일반/연예/스포츠/검색어별 다중 페이지 크롤링 |
| Chapter05 | 쿠팡 | 상품 목록, 광고 제거, 검색어 크롤링 |
| Chapter06 | 네이버 이미지 | 이미지 URL 추출 및 자동 다운로드 |
| Chapter07 | 구글 이미지 | 대용량 이미지 추출, 클릭 인터셉트 처리 |
| Chapter08 | 유튜브 | 키워드 검색 결과 수집 및 저장 |
| Chapter09 | 네이버 금융 | 주가 데이터 수집 |
| Chapter10 | 네이버 지도 | 키워드 검색, iframe 처리, 무한 스크롤 |

## 기술 스택

- Python 3.x
- Selenium 4.x
- BeautifulSoup4
- pandas, numpy
- webdriver-manager (드라이버 자동 설치)

## 설치

```bash
pip install -r requirements.txt
```

ChromeDriver는 `webdriver-manager` 또는 `chromedriver-autoinstaller`가 자동으로 설치합니다.

## 네이버 로그인 예제 사용 시

`.env.example`을 복사해 `.env`를 만들고 네이버 계정 정보를 입력합니다.

```bash
cp .env.example .env
```

```env
NAVER_ID=your_naver_id
NAVER_PW=your_naver_password
```

## 파일 구조

```
├── naver_login.py                          # 네이버 로그인 자동화
├── selenium_basic_setting.py               # Selenium 기본 설정
├── selenium_infinity_scroll.py             # 무한 스크롤 처리
├── Chapter04_naver/                        # 네이버 뉴스 크롤링
│   ├── 01.siljeon_naver_news_general.py
│   ├── 02.siljeon_naver_news_entertainments.py
│   ├── 03.siljeon_naver_news_sports.py
│   ├── 04.siljeon_naver_news_searchword.py
│   └── 05.siljeon_naver_news_multi_pages.py
├── Chapter05_coupang/                      # 쿠팡 상품 크롤링
├── Chapter06_naver_image/                  # 네이버 이미지 크롤링
├── Chapter07_google_image/                 # 구글 이미지 크롤링
├── Chapter08_youtube_crawling/             # 유튜브 크롤링
├── Chapter09_naver_finance/                # 네이버 금융 크롤링
└── Chapter10_naver_map/                    # 네이버 지도 크롤링
```

## 주의사항

- 크롤링은 각 사이트의 이용약관을 준수하여 사용하세요.
- 과도한 요청은 IP 차단으로 이어질 수 있으니 `time.sleep()`으로 적절한 딜레이를 추가하세요.
- 사이트 구조 변경 시 CSS 셀렉터 수정이 필요할 수 있습니다.
