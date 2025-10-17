import requests
from bs4 import BeautifulSoup
import pandas as pd

class PromotionsScraper:
    def fetch_promotions(self):
        jobs = []
        # Airdrops.io
        url = "https://airdrops.io/latest/"
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for card in soup.select('.airdrops .card'):
            title = card.select_one('.card-title')
            link = card.find('a', href=True)
            if title and link:
                jobs.append({
                    "title": title.text.strip(),
                    "link": link['href'],
                    "source": "Airdrops.io"
                })
        # Remotive (AI/Model Training)
        url2 = "https://remotive.com/remote-jobs/search?search=ai+model+training"
        resp2 = requests.get(url2, headers={"User-Agent": "Mozilla/5.0"})
        soup2 = BeautifulSoup(resp2.text, "html.parser")
        for job in soup2.select('.job-list-card'):
            title = job.select_one('.job-title')
            link = job.find('a', href=True)
            if title and link:
                jobs.append({
                    "title": title.text.strip(),
                    "link": f"https://remotive.com{link['href']}",
                    "source": "Remotive"
                })
        return jobs

    def save_promotions(self, promotions):
        df = pd.DataFrame(promotions)
        df.to_csv("promotions_jobs.csv", index=False)