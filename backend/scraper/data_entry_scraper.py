import requests
from bs4 import BeautifulSoup
import pandas as pd

class DataEntryScraper:
    def fetch_data_entry_jobs(self):
        jobs = []
        # RemoteOK
        url = "https://remoteok.com/remote-data+entry-jobs"
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for row in soup.select('tr.job'):
            title = row.get('data-position')
            link = row.get('data-url')
            if title and link:
                jobs.append({
                    "title": title,
                    "link": f"https://remoteok.com{link}",
                    "source": "RemoteOK"
                })
        # WeWorkRemotely
        url2 = "https://weworkremotely.com/remote-jobs/search?term=data+entry"
        resp2 = requests.get(url2, headers={"User-Agent": "Mozilla/5.0"})
        soup2 = BeautifulSoup(resp2.text, "html.parser")
        for li in soup2.select('section.jobs li.feature'):
            a = li.find('a', href=True)
            title = li.find('span', class_='title')
            if a and title:
                jobs.append({
                    "title": title.text.strip(),
                    "link": f"https://weworkremotely.com{a['href']}",
                    "source": "WeWorkRemotely"
                })
        return jobs

    def save_data_entry_jobs(self, job_listings):
        df = pd.DataFrame(job_listings)
        df.to_csv("data_entry_jobs.csv", index=False)