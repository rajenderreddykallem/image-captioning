"""Caption every image on a web page and save the results to a text file.

Usage:  python url_captioner.py <page-url> [-o captions.txt]
"""
import argparse
from io import BytesIO
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from PIL import Image

from captioner import caption_image

HEADERS = {"User-Agent": "image-captioning-learning-project"}
MIN_PIXELS = 400  # skips icons and tracking pixels


def image_urls(page_url):
    """Return the unique image addresses on a page, in page order."""
    response = requests.get(page_url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    sources = (img.get("src") or img.get("data-src") for img in soup.find_all("img"))
    urls = (urljoin(page_url, src) for src in sources if src)
    return list(dict.fromkeys(url for url in urls if url.startswith(("http://", "https://"))))


def main():
    parser = argparse.ArgumentParser(description="Caption the images on a web page.")
    parser.add_argument("url", help="address of the web page")
    parser.add_argument("-o", "--output", default="captions.txt", help="output file")
    args = parser.parse_args()

    urls = image_urls(args.url)
    print(f"Found {len(urls)} image(s) on {args.url}")

    written = 0
    with open(args.output, "w", encoding="utf-8") as output:
        for url in urls:
            try:
                response = requests.get(url, headers=HEADERS, timeout=30)
                response.raise_for_status()
                image = Image.open(BytesIO(response.content))
                if image.width * image.height < MIN_PIXELS:
                    print(f"Skipped (too small): {url}")
                    continue
                line = f"{url}: {caption_image(image)}"
            except (requests.RequestException, OSError, ValueError) as error:
                # SVG and broken files land here; carry on with the rest.
                print(f"Skipped: {url} ({error})")
                continue
            print(line)
            output.write(line + "\n")
            written += 1

    print(f"Saved {written} caption(s) to {args.output}")


if __name__ == "__main__":
    main()
