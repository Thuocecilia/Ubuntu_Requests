import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    #  Ask the user for (url) input
    url = input("Enter the URL of the image you want to fetch: ").strip()

    
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        
        response = requests.get(url, stream=True)
        response.raise_for_status() 

    
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        save_path = os.path.join(save_dir, filename)

        
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image successfully fetched and saved as: {save_path}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"❌ Request error occurred: {req_err}")
    except Exception as err:
        print(f"❌ An unexpected error occurred: {err}")

if __name__ == "__main__":
    fetch_image()
