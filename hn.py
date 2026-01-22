import requests 
from bs4 import BeautifulSoup
from urllib.parse import urlparse

hn_url="https://news.ycombinator.com/news"

def fetch_hn():
    res=requests.get(
        hn_url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20

    )
    res.raise_for_status()
    return res.text

def parse_hn(html,min_points=200):
    soup=BeautifulSoup(html,"html.parser")
    items=[]

    for row in soup.select("tr.athing"):
        a=row.select_one(".titleline a")
        if not a:
            continue

        title=a.get_text(strip=True)
        link=a.get("href")
        if link and link.startswith("http"):
            domain = urlparse(link).netloc
        else:
            domain = "news.ycombinator.com"
        subtext_row=row.find_next_sibling("tr")
        score_el=subtext_row.select_one(".score") if subtext_row else None
        points=int(score_el.get_text(strip=True).split()[0])if score_el else 0

        if points>= min_points:
            items.append({"title": title, "link": link, "points": points, "domain": domain})
        
    items.sort(key=lambda k:k["points"],reverse=True)
    return items

def get_top_hn(min_points=200):
    html=fetch_hn()
    return parse_hn(html,min_points=min_points)





