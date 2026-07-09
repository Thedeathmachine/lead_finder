from modules.processor.identity import extract_shortcode
from modules.processor.deduplicator import find_duplicate, upgrade_priority
from modules.database.models import create_lead


def inject_post(url):

    shortcode = extract_shortcode(url)

    existing = find_duplicate(shortcode)

    if existing:

        upgrade_priority(existing[0])
        print("[INJECT] Existing lead boosted:", existing[0])
        return existing[0]


    source = {
        "shortcode": shortcode,
        "post_url": url,
        "priority": 100,
        "source_type": "manual"
    }


    lead_id = create_lead(
        source_data=source,
        state="Pending"
    )


    print("[INJECT] New priority lead:", lead_id)

    return lead_id
