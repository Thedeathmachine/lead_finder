DEFAULT_SETTINGS = {
    "project": {
        "name": "Lead Finder",
        "default_city": "Kolkata"
    },

    "pipeline": {
        "pending_days": 3,
        "review_days": 10,
        "rejected_days": 5,
        "contender_days": 30,
        "final_days": 30
    },

    "google_sheets": {
        "spreadsheet_url": "",
        "contender_tab": "Contender",
        "final_tab": "Final"
    },

    "scraper": {
        "provider": "manual",
        "city": "Kolkata",
        "max_posts": 20
    },

    "vlm": {
        "provider": "qwen",
        "confidence": 0.75
    }
}
