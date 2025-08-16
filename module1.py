import configparser
import logging
import requests

def load_config():
    """Load configuration from config.ini."""
    config = configparser.ConfigParser()
    config.read('config.ini')
    return config['GOOGLE_NEWS']['url'], config['DATABASE']

def fetch_webpage(url):
    """Fetch the HTML content of a webpage."""
    try:
        logging.info(f"Fetching webpage from: {url}")
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad status codes
        return response.text
    except requests.exceptions.RequestException as e:
        logging.error(f"Failed to fetch webpage: {e}")
        return None