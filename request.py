import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    #  Prompt user for image URL
    url = input("Enter the URL of the image: ").strip()
    
    #  Create directory "Fetched_Images" if not exists
    save_dir = Path("Fetched_Images")
    save_dir.mkdir(exist_ok=True)
    
    try:
        # Fetch image from the web
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise HTTPError if bad status
        
        #  Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If no filename, generate one
        if not filename:
            filename = "downloaded_image.jpg"
        
        # Full path to save file
        save_path = save_dir / filename
        
        #  Save image in binary mode
        with open(save_path, "wb") as f:
            f.write(response.content)
        
        print(f" Image successfully fetched and saved as: {save_path}")
    
    except requests.exceptions.RequestException as e:
        # Respectful error handling
        print(f"⚠️ Could not fetch image. Reason: {e}")

if __name__ == "__main__":
    print(" Ubuntu-Inspired Image Fetcher")
    print('"I am because we are" – Let’s share and connect with the web community.\n')
    fetch_image()
