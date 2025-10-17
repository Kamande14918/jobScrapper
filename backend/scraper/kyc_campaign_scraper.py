import requests
from bs4 import BeautifulSoup
import pandas as pd
from selenium import webdriver

class KYC_CampaignScraper:
    def fetch_kyc_jobs(self):
        jobs = []
        # --- AirdropAlert ---
        driver = webdriver.Chrome()
        driver.get("https://airdropalert.com/airdrops")
        html = driver.page_source
        soup = BeautifulSoup(html, "html.parser")
        driver.quit()

        cards = soup.select('.card')
        print(f"Found {len(cards)} cards on AirdropAlert")
        for card in cards:
            title = card.select_one('.card-title')
            link = card.find('a', href=True)
            if title and link:
                print(f"  - Found: {title.text.strip()} ({link['href']})")
                jobs.append({
                    "title": title.text.strip(),
                    "link": link['href'],
                    "source": "AirdropAlert"
                })

        # --- CryptoJobsList ---
        url2 = "https://cryptojobslist.com/kyc-compliance-jobs"
        resp2 = requests.get(url2, headers={"User-Agent": "Mozilla/5.0"})
        print(f"CryptoJobsList status: {resp2.status_code}")
        soup2 = BeautifulSoup(resp2.text, "html.parser")
        # Find all job links in the jobs list section
        jobs_section = soup2.find('section')
        if jobs_section:
            job_links = jobs_section.find_all('a', href=True)
            print(f"Found {len(job_links)} job links in jobs section on CryptoJobsList")
            for link in job_links:
                title = link.find('h2')
                if title:
                    print(f"  - Found: {title.text.strip()} ({link['href']})")
                    jobs.append({
                        "title": title.text.strip(),
                        "link": f"https://cryptojobslist.com{link['href']}",
                        "source": "CryptoJobsList"
                    })
        else:
            print("No jobs section found on CryptoJobsList.")

        print(f"Total jobs found: {len(jobs)}")
        return jobs

    def save_kyc_jobs(self, job_listings):
        print(f"Saving {len(job_listings)} KYC campaign jobs to kyc_campaign_jobs.csv")
        df = pd.DataFrame(job_listings)
        df.to_csv("kyc_campaign_jobs.csv", index=False)