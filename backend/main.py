# File: /job-scraper/job-scraper/backend/main.py

from scraper.promotions_scraper import PromotionsScraper
from scraper.kyc_campaign_scraper import KYC_CampaignScraper
from scraper.data_entry_scraper import DataEntryScraper

def main():
    print("Starting job scraping...")

    # Promotions/Airdrops/AI Model Training
    print("Fetching promotions/airdrops/AI jobs...")
    promotions_scraper = PromotionsScraper()
    promotions = promotions_scraper.fetch_promotions()
    promotions_scraper.save_promotions(promotions)
    print(f"Saved {len(promotions)} promotion jobs to promotions_jobs.csv")

    # KYC Campaigns
    print("Fetching KYC campaign jobs...")
    kyc_scraper = KYC_CampaignScraper()
    kyc_jobs = kyc_scraper.fetch_kyc_jobs()
    kyc_scraper.save_kyc_jobs(kyc_jobs)
    print(f"Saved {len(kyc_jobs)} KYC campaign jobs to kyc_campaign_jobs.csv")

    # Data Entry
    print("Fetching data entry jobs...")
    data_entry_scraper = DataEntryScraper()
    data_entry_jobs = data_entry_scraper.fetch_data_entry_jobs()
    data_entry_scraper.save_data_entry_jobs(data_entry_jobs)
    print(f"Saved {len(data_entry_jobs)} data entry jobs to data_entry_jobs.csv")

    print("Job scraping completed.")

if __name__ == "__main__":
    main()