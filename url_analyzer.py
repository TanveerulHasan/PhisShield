
import ipaddress
import re
from urllib.parse import urlparse


# STEP 1: URL VALIDATION

def validate_url(url):
    """Validate the basic structure of an HTTP/HTTPS URL."""

    # Check input type and empty input
    if not isinstance(url, str) or not url.strip():
        return False

    url = url.strip()

    # Reject whitespace
    if any(char.isspace() for char in url):
        return False

    try:
        parsed = urlparse(url)

        # Allow only HTTP and HTTPS
        if parsed.scheme.lower() not in ("http", "https"):
            return False

        # Hostname must exist
        hostname = parsed.hostname

        if not hostname:
            return False

        # Reject username and password in URL
        if parsed.username is not None or parsed.password is not None:
            return False

        # Validate port
        port = parsed.port

        if port is not None and not (1 <= port <= 65535):
            return False

        # Check whether hostname is an IP address
        try:
            ipaddress.ip_address(hostname)
            return True

        except ValueError:
            pass

        # Validate domain hostname
        hostname = hostname.rstrip(".")

        if not hostname or len(hostname) > 253:
            return False

        labels = hostname.split(".")

        for label in labels:

            if not label or len(label) > 63:
                return False

            if not re.fullmatch(
                r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?",
                label
            ):
                return False

        return True

    except ValueError:
        return False


# STEP 2: URL FEATURE EXTRACTION

def analyze_url(url):
    """Extract URL-based indicators after validation."""

    if not validate_url(url):
        return None

    url = url.strip()
    parsed = urlparse(url)
    hostname = parsed.hostname or ""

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
        "https": 1 if parsed.scheme.lower() == "https" else 0,
        "has_ip": has_ip
    }

    return features


# STEP 3: VALIDATION TESTING

if __name__ == "__main__":

    test_urls = [
        "https://google.com",
        "http://example.com/login",
        "http://192.168.1.1",
        "https://example.com:443",
        "https://sub.example.co.in",
        "https://-example.com",
        "https://example-.com",
        "https://example.com:99999",
        "https://example.com/login page",
        "ftp://example.com",
        "google.com",
        "",
        None
    ]

    print("\n--- URL VALIDATION TESTS ---")

    for url in test_urls:
        print(repr(url), "->", validate_url(url))

    print("\n--- URL ANALYSIS TESTS ---")

    analysis_urls = [
        "https://google.com",
        "http://192.168.1.1",
        "https://secure-login-example.com",
        "google.com"
    ]

    for url in analysis_urls:
        print("\nURL:", url)
        print("Features:", analyze_url(url))
