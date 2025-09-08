import os
import re
import requests
from urllib.parse import urlparse
from pathlib import Path

def sanitize_filename(filename):
    # Remove unsafe characters for most filesystems
    return re.sub(r'[\\/*?:"<>|]', "_", filename)

def fetch_image():
    url = input("Enter the image URL: ").strip()
    output_dir = Path("Fetched_Images")
    output_dir.mkdir(exist_ok=True)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename or no extension, infer from content-type
        if not filename or '.' not in filename:
            content_type = response.headers.get('content-type', '')
            if 'image/' in content_type:
                ext = content_type.split('/')[-1].split(';')[0]
                filename = f"downloaded_image.{ext}"
            else:
                filename = "downloaded_image.jpg"

        filename = sanitize_filename(filename)
        filepath = output_dir / filename

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully saved as {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please provide a valid one.")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Check your internet connection.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error occurred: {e.response.status_code} {e.response.reason}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    fetch_image()
