
import ipaddress
from urllib.parse import urlparse


# 1. Extract URL Length
def extract_url_length(url):
    return len(url)


# 2. Extract Hostname Length
def extract_hostname_length(url):
    parsed_url = urlparse(url)
    hostname = parsed_url.hostname or ""

    return len(hostname)


# 3. Extract Dot Count
def extract_dot_count(url):
    parsed_url = urlparse(url)
    hostname = parsed_url.hostname or ""

    return hostname.count(".")


# 4. Extract Hyphen Count
def extract_hyphen_count(url):
    parsed_url = urlparse(url)
    hostname = parsed_url.hostname or ""

    return hostname.count("-")


# 5. Extract HTTPS Indicator
def extract_https_indicator(url):
    parsed_url = urlparse(url)

    if parsed_url.scheme == "https":
        return 1
    else:
        return 0


# 6. Extract IP Address Indicator
def extract_ip_indicator(url):
    parsed_url = urlparse(url)
    hostname = parsed_url.hostname or ""

    try:
        ipaddress.ip_address(hostname)
        return 1

    except ValueError:
        return 0


# 7. Extract All Features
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


# 8. Test Multiple URLs
if __name__ == "__main__":

    test_urls = [
        "https://google.com",
        "http://192.168.1.1",
        "https://secure-login-example.com"
    ]

    for url in test_urls:

        print("\nURL:", url)
        print("Features:", extract_all_features(url))
