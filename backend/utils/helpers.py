import requests
from bs4 import BeautifulSoup
import pandas as pd

def make_request(url, headers=None, timeout=10):
    """Make a GET request and return the response object."""
    if headers is None:
        headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers, timeout=timeout)
    resp.raise_for_status()
    return resp

def parse_html(html_content):
    """Parse HTML content with BeautifulSoup."""
    return BeautifulSoup(html_content, 'html.parser')

def save_to_csv(data, filename):
    """Save a list of dicts to a CSV file using pandas."""
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)

def load_from_csv(filename):
    """Load a CSV file into a pandas DataFrame."""
    return pd.read_csv(filename)