
import ipaddress
import re

from urllib.parse import urlparse


def validate_url(url):
    """
    Validate basic HTTP/HTTPS URL structure.
    This checks URL format, not website safety.
    """

    # 1. Check input
    if not isinstance(url, str) or not url.strip():
        return False

    url = url.strip()

    # 2. Reject whitespace and control characters
    if any(char.isspace() or ord(char) < 32 for char in url):
        return False

    try:
        parsed = urlparse(url)

        # 3. Allow only HTTP and HTTPS
        if parsed.scheme.lower() not in ("http", "https"):
            return False

        # 4. Require network location
        if not parsed.netloc:
            return False

        # 5. Hostname must exist
        hostname = parsed.hostname

        if not hostname:
            return False

        # 6. Reject username/password
        if parsed.username is not None or parsed.password is not None:
            return False

        # 7. Validate port
        port = parsed.port

        if port is not None and not (1 <= port <= 65535):
            return False

        # 8. Check IP address
        try:
            ipaddress.ip_address(hostname)
            return True

        except ValueError:
            pass

        # 9. Normalize domain hostname
        hostname = hostname.rstrip(".")

        if not hostname or len(hostname) > 253:
            return False

        # 10. Convert international domain names to ASCII
        try:
            hostname = hostname.encode("idna").decode("ascii")

        except UnicodeError:
            return False

        # 11. Validate domain labels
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


# 12. Test URL validation
if __name__ == "__main__":

    test_urls = [
        "https://google.com",
        "http://192.168.1.1",
        "https://[2001:db8::1]",
        "ftp://example.com",
        "google.com",
        "",
        "https://",
        "https://example.com:99999",
        "https://-example.com",
        "https://example.com/login page",
        "https://user:pass@example.com",
        "https://example.com",
        "https://example.com.",
        "https://example.com:443",
        "https://例え.テスト"
    ]

    for url in test_urls:
        print(f"{url!r} -> {validate_url(url)}")
