import logging
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup



def extract_thumbnails_and_headlines(html_content, base_url):
    """Extract thumbnails and headlines from the 'Top Stories' page."""
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        stories = []

        # Find all articles on the page
        articles = soup.find_all('article', {'class': 'IBr9hb'})

        for article in articles:
            # Extract the thumbnail URL
            thumbnail = article.find('img', {'class': 'Quavad vwBmvb'})
            thumbnail_url = thumbnail['src'] if thumbnail and 'src' in thumbnail.attrs else None

            # Extract the headline
            headline = article.find('a', {'class': 'gPFEn'})
            headline_text = headline.text.strip() if headline else None

            # Extract the article URL
            article_url = headline['href'] if headline and 'href' in headline.attrs else None

            if thumbnail_url and headline_text and article_url:
                # Construct the full thumbnail and article URLs using the base URL
                full_thumbnail_url = urljoin(base_url, thumbnail_url)
                full_article_url = urljoin(base_url, article_url)
                stories.append({
                    'thumbnail': full_thumbnail_url,
                    'headline': headline_text,
                    'article_url': full_article_url
                })
                logging.info(f"Extracted: Thumbnail = {full_thumbnail_url}, Headline = {headline_text}, Article URL = {full_article_url}")
            else:
                logging.warning("Skipping article due to missing thumbnail, headline, or article URL.")

        return stories
    except Exception as e:
        logging.error(f"Error while extracting thumbnails and headlines: {e}")
        return []