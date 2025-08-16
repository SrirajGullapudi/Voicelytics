import requests
from bs4 import BeautifulSoup
import configparser
import logging
from urllib.parse import urljoin
import psycopg2
from datetime import datetime
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')



def get_existing_headlines(conn):
    """Fetch all existing headlines from the database."""
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT headline FROM headlines;")
            headlines = [row[0] for row in cur.fetchall()]
            return headlines
    except Exception as e:
        logging.error(f"Error while fetching existing headlines: {e}")
        return []

def fetch_image(url):
    """Fetch the binary data of an image from a URL."""
    try:
        logging.info(f"Fetching image from: {url}")
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad status codes
        return response.content  # Return binary data
    except requests.exceptions.RequestException as e:
        logging.error(f"Failed to fetch image: {e}")
        return None

def insert_image(conn, image_data):
    """Insert an image into the 'images' table."""
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO images (image_data) VALUES (%s) RETURNING id;",
                (image_data,)
            )
            image_id = cur.fetchone()[0]
            conn.commit()
            logging.info(f"Inserted image with ID: {image_id}")
            return image_id
    except Exception as e:
        logging.error(f"Failed to insert image: {e}")
        return None

def insert_headline(conn, headline, article_url, scrape_timestamp, image_id):
    """Insert a headline into the 'headlines' table."""
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO headlines (headline, article_url, scrape_timestamp, image_id) VALUES (%s, %s, %s, %s);",
                (headline, article_url, scrape_timestamp, image_id)
            )
            conn.commit()
            logging.info(f"Inserted headline: {headline}")
    except Exception as e:
        logging.error(f"Failed to insert headline: {e}")

def is_similar(headline, existing_headlines, threshold=0.9):
    """Check if a headline is similar to any existing headlines using NLP."""
    try:
        # Generate embeddings for the new headline and existing headlines
        new_embedding = model.encode(headline, convert_to_tensor=True)
        existing_embeddings = model.encode(existing_headlines, convert_to_tensor=True)

        # Calculate cosine similarity
        similarities = util.cos_sim(new_embedding, existing_embeddings)

        # Extract the maximum similarity value
        max_similarity = similarities.max().item()  # Convert tensor to Python float

        # Check if the maximum similarity exceeds the threshold
        return max_similarity > threshold
    except Exception as e:
        logging.error(f"Error while checking similarity: {e}")
        return False
