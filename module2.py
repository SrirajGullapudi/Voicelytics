from bs4 import BeautifulSoup
import logging
from urllib.parse import urljoin



def extract_top_stories_link(html_content, base_url):
    """Extract the 'Top Stories' link from the Google News home page."""
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Look for the "Top Stories" link using the class name
        top_stories_link = soup.find('a', {'class': 'aqvwYd'})
        
        if top_stories_link and 'href' in top_stories_link.attrs:
            # Construct the full URL using the base URL
            top_stories_url = urljoin(base_url, top_stories_link['href'])
            logging.info(f"Found 'Top Stories' link: {top_stories_url}")
            return top_stories_url
        else:
            logging.error("Could not find 'Top Stories' link on the page.")
            return None
    except Exception as e:
        logging.error(f"Error while extracting 'Top Stories' link: {e}")
        return None