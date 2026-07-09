from datetime import datetime


def scrape():
    return [
        {
            "source_id": "mock_001",

            "post": {
                "url": "https://instagram.com/p/mock001",
                "caption": "Pottery workshop in Kolkata this Sunday",
                "timestamp": str(datetime.now()),
                "media_type": "image",
                "media_urls": [
                    "mock_image_001.jpg"
                ]
            },

            "account": {
                "username": "pottery_studio",
                "profile_url": "instagram.com/pottery_studio",
                "followers": 12500,
                "verified": False
            },

            "engagement": {
                "likes": 540,
                "comments": 38,
                "views": 4000
            },

            "location": {
                "location_hints": [
                    "Kolkata"
                ]
            }
        }
    ]
