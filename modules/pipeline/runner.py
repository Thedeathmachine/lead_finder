from modules.scraper.mock import scrape
from modules.vlm.mock import MockVLM

from modules.database.models import create_lead
from modules.database.field_values import save_field_values

from modules.processor.normalizer import normalize
from modules.processor.deduplicator import find_duplicate


def run_pipeline():

    print("[PIPELINE] Starting")

    vlm = MockVLM()

    created = []

    for raw_post in scrape():

        post = normalize(raw_post)

        print("[NORMALIZED]", post["shortcode"])

        if find_duplicate(post["shortcode"]):
            print("[DUPLICATE] Skipped:", post["shortcode"])
            continue


        extracted = vlm.extract(
            source_data=post
        )


        lead_id = create_lead(
            source_data=post,
            extracted_data=extracted,
            state="Pending"
        )


        save_field_values(
            lead_id,
            extracted
        )


        created.append(lead_id)

        print("[CREATED LEAD]", lead_id)


    print("[PIPELINE] Finished")

    return created
