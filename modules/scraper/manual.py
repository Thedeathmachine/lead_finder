from modules.processor.identity import extract_shortcode


def create_manual_source(url):

    return {
        "shortcode": extract_shortcode(url),
        "post_url": url,
        "caption": "",
        "media": {
            "type": "unknown",
            "urls": []
        },
        "account": {},
        "engagement": {},
        "location_hints": [],

        "priority": 100,
        "source_type": "manual"
    }
