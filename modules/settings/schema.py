DEFAULT_SETTINGS = {

    "project": {
        "default_city": "Tricity"
    },

    "states": [
        "pending",
        "review",
        "rejected",
        "contender",
        "finalised"
    ],

    "pipeline": {
        "auto_cleanup": True,
        "pending_retention_days": 3,
        "review_retention_days": 7,
        "rejected_retention_days": 7,
        "contender_retention_days": 30,
        "finalised_retention_days": 30
    }

}
