# Job Scraper

This project is designed to automatically scrape the web for online entry-level jobs, including promotions, KYC campaign surveys, data entry jobs, and other remote job opportunities. 

## Project Structure

```
job-scraper
├── backend
│   ├── scraper
│   │   ├── __init__.py
│   │   ├── indeed_scraper.py
│   │   ├── promotions_scraper.py
│   │   ├── kyc_campaign_scraper.py
│   │   └── data_entry_scraper.py
│   ├── utils
│   │   └── helpers.py
│   ├── main.py
│   └── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd job-scraper
   ```
3. Install the required dependencies:
   ```
   pip install -r backend/requirements.txt
   ```

## Usage

To run the job scraper, execute the following command:
```
python backend/main.py
```

## Scrapers

- **IndeedScraper**: Scrapes job listings from Indeed. 
  - Methods: `fetch_jobs`, `parse_job_data`, `save_jobs`

- **PromotionsScraper**: Scrapes promotional job listings.
  - Methods: `fetch_promotions`, `parse_promotion_data`, `save_promotions`

- **KYC_CampaignScraper**: Scrapes KYC campaign surveys.
  - Methods: `fetch_kyc_jobs`, `parse_kyc_data`, `save_kyc_jobs`

- **DataEntryScraper**: Scrapes data entry job listings.
  - Methods: `fetch_data_entry_jobs`, `parse_data_entry_data`, `save_data_entry_jobs`

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.