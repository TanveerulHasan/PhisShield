
import ipaddress
import re
from urllib.parse import urlparse


# STEP 1: URL VALIDATION

def validate_url(url):

    # Check empty input
    if not url or not url.strip():
        return False

    # Reject whitespace inside URL
    if any(char.isspace() for char in url):
        return False

    try:
        result = urlparse(url)

        # Allow only HTTP and HTTPS
        if result.scheme not in ("http", "https"):
            return False

                # Check hostname
        if not result.hostname:
            return False

        hostname = result.hostname

        # Check whether hostname is an IP address
        try:
            ipaddress.ip_address(hostname)
            is_ip = True

        except ValueError:
            is_ip = False

        # Validate domain hostname format
        if not is_ip:

            labels = hostname.rstrip(".").split(".")

            if len(hostname) > 253:
                return False

            for label in labels:

                if not label or len(label) > 63:
                    return False

                if not re.fullmatch(
                    r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?",
                    label
                ):
                    return False
        # Check whether port is valid
        port = result.port

        if port is not None and not (1 <= port <= 65535):
            return False

        return True

    except ValueError:
        return False


# STEP 2: URL FEATURE EXTRACTION

def analyze_url(url):

    # Validate URL before analysis
    if not validate_url(url):
        return None

    result = urlparse(url)

    hostname = result.hostname or ""

    # IP address detection
    try:
        ipaddress.ip_address(hostname)
        has_ip = 1

    except ValueError:
        has_ip = 0

    # Extract URL features
    features = {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "dot_count": hostname.count("."),
        "hyphen_count": hostname.count("-"),
        "https": 1 if result.scheme == "https" else 0,
        "has_ip": has_ip
    }

    return features


# STEP 3: VALIDATION TESTING

test_urls = [
    "https://google.com",
    "http://example.com/login",
    "",
    "google.com",
    "ftp://example.com",
    "https://example.com:99999",
    "https://example.com/login page",
    "http://192.168.1.1"
]

print("\n--- URL VALIDATION TESTS ---")

for url in test_urls:
    print(url, "->", validate_url(url))


# STEP 4: URL ANALYSIS TESTING

analysis_urls = [
    "https://google.com",
    "google.com",
    "http://192.168.1.1"
]

print("\n--- URL ANALYSIS TESTS ---")

for url in analysis_urls:
    print("\nURL:", url)
    print("Features:", analyze_url(url))

print("\n--- HOSTNAME VALIDATION TESTS ---")

print(validate_url("https://example.com"))
print(validate_url("https://-example.com"))
print(validate_url("https://example-.com"))
print(validate_url("https://sub.example.co.in"))
print(validate_url("http://192.168.1.1"))