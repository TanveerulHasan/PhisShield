
import ipaddress
from urllib.parse import urlparse


# 1. Safely parse URL
def parse_url(url):
    if not isinstance(url, str) or not url.strip():
        return None

    try:
        return urlparse(url.strip())

    except ValueError:
        return None


# 2. Extract URL Length
def extract_url_length(url):
    if not isinstance(url, str):
        return 0

    return len(url)


# 3. Extract Hostname Length
def extract_hostname_length(url):
    parsed_url = parse_url(url)

    if parsed_url is None:
        return 0

    try:
        hostname = parsed_url.hostname or ""
        return len(hostname)

    except ValueError:
        return 0


# 4. Extract Dot Count
def extract_dot_count(url):
    parsed_url = parse_url(url)

    if parsed_url is None:
        return 0

    try:
        hostname = parsed_url.hostname or ""
        return hostname.count(".")

    except ValueError:
        return 0


# 5. Extract Hyphen Count
def extract_hyphen_count(url):
    parsed_url = parse_url(url)

    if parsed_url is None:
        return 0

    try:
        hostname = parsed_url.hostname or ""
        return hostname.count("-")

    except ValueError:
        return 0


# 6. Extract HTTPS Indicator
def extract_https_indicator(url):
    parsed_url = parse_url(url)

    if parsed_url is None:
        return 0

    return int(parsed_url.scheme.lower() == "https")


# 7. Extract IP Address Indicator
def extract_ip_indicator(url):
    parsed_url = parse_url(url)

    if parsed_url is None:
        return 0

    try:
        hostname = parsed_url.hostname or ""

        if not hostname:
            return 0

        ipaddress.ip_address(hostname)
        return 1

    except ValueError:
        return 0


# 8. Extract All Features
def extract_all_features(url):

    features = {
        "url_length": extract_url_length(url),
        "hostname_length": extract_hostname_length(url),
        "dot_count": extract_dot_count(url),
        "hyphen_count": extract_hyphen_count(url),
        "https": extract_https_indicator(url),
        "has_ip": extract_ip_indicator(url)
    }

    return features


# 9. Test Multiple URLs
if __name__ == "__main__":

    test_urls = [
        "https://google.com",
        "http://192.168.1.1",
        "https://secure-login-example.com",
        "https://example.com",
        "https://[invalid-ipv6",
        ""
    ]

    for url in test_urls:

        print("\nURL:", url)
        print("Features:", extract_all_features(url))
