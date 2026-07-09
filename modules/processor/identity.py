import re


def extract_shortcode(url):

    if not url:
        return None

    patterns = [
        r"/p/([^/?]+)",
        r"/reel/([^/?]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, url)

        if match:
            return match.group(1)

    return None
