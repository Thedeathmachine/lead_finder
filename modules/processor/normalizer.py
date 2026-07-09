from modules.processor.identity import extract_shortcode


def normalize(raw):

    post_url = raw.get("post", {}).get("url")

    return {
        "shortcode": extract_shortcode(post_url),
        "post_url": post_url,

        "caption": raw.get("post", {}).get("caption"),
        "timestamp": raw.get("post", {}).get("timestamp"),

        "media": {
            "type": raw.get("post", {}).get("media_type"),
            "urls": raw.get("post", {}).get("media_urls", [])
        },

        "account": raw.get("account", {}),

        "engagement": raw.get("engagement", {}),

        "location_hints": raw.get("location", {}).get(
            "location_hints",
            []
        ),

        "priority": 0,
        "source_type": "scraper"
    }
