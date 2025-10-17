# backend/scraper/__init__.py

from .indeed_scraper import IndeedScraper
from .promotions_scraper import PromotionsScraper
from .kyc_campaign_scraper import KYC_CampaignScraper
from .data_entry_scraper import DataEntryScraper

__all__ = [
    'IndeedScraper',
    'PromotionsScraper',
    'KYC_CampaignScraper',
    'DataEntryScraper'
]