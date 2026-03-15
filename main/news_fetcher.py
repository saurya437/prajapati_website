import feedparser
from datetime import datetime
import re
import requests
from bs4 import BeautifulSoup
from .models import News


def clean_html(text):
    clean = re.compile('<.*?>')
    return re.sub(clean, '', text)


def extract_image(url):

    try:
        r = requests.get(url, timeout=5)
        soup = BeautifulSoup(r.text, "html.parser")

        # og:image meta tag
        meta = soup.find("meta", property="og:image")

        if meta:
            return meta["content"]

    except:
        pass

    return "https://via.placeholder.com/800x500.png?text=News"
    


def fetch_news():

    urls = [

        "https://news.google.com/rss/search?q=kumhar+india&hl=hi&gl=IN&ceid=IN:hi",

        "https://news.google.com/rss/search?q=mitti+kala+india&hl=hi&gl=IN&ceid=IN:hi",

        "https://news.google.com/rss/search?q=pottery+india&hl=hi&gl=IN&ceid=IN:hi"

    ]

    for url in urls:

        feed = feedparser.parse(url)

        for entry in feed.entries[:10]:

            if not News.objects.filter(source_link=entry.link).exists():

                description = clean_html(entry.summary)

                image = extract_image(entry.link)

                News.objects.create(

                    title=entry.title,
                    description=description,
                    source_link=entry.link,
                    category="मिट्टी कला",
                    image=image,
                    published_date=datetime(*entry.published_parsed[:6])

                )