
from urllib.parse import urlparse


def validate_url(url):

    # Check whether input is empty
    if not url or not url.strip():
        return False

    # Parse the URL
    parsed_url = urlparse(url)

    # Check URL scheme
    if parsed_url.scheme not in ("http", "https"):
        return False

    # Check hostname
    if not parsed_url.hostname:
        return False

    return True


# Test multiple URLs
if __name__ == "__main__":

    test_urls = [
        "https://google.com",
        "http://192.168.1.1",
        "ftp://example.com",
        "google.com",
        "",
        "https://"
    ]

    for url in test_urls:
        print("URL:", url)
        print("Valid:", validate_url(url))
        print("--------------------")
