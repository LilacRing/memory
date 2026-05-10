import requests
from bs4 import BeautifulSoup

# Simple "Hello World" Web Scraper
# This scraper fetches a webpage and extracts basic information

def scrape_hello_world():
    """
    A simple web scraper that fetches a webpage and prints basic info
    """
    try:
        # URL to scrape (using httpbin.org as a safe example)
        url = "https://httpbin.org/html"
        
        # Send a GET request to the URL
        response = requests.get(url, timeout=5)
        
        # Check if request was successful
        if response.status_code == 200:
            print("Hello, World! Web Scraper")
            print("=" * 50)
            print(f"✓ Successfully fetched: {url}")
            print(f"✓ Status Code: {response.status_code}")
            
            # Parse the HTML content
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract the title
            title = soup.title
            if title:
                print(f"✓ Page Title: {title.string}")
            
            # Extract all paragraphs
            paragraphs = soup.find_all('p')
            print(f"✓ Number of paragraphs: {len(paragraphs)}")
            
            # Print first paragraph
            if paragraphs:
                print(f"✓ First paragraph content: {paragraphs[0].text[:100]}...")
            
            print("=" * 50)
            print("Scraping completed successfully!")
            
        else:
            print(f"Error: Status code {response.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    scrape_hello_world()
