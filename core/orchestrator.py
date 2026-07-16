from core.database import get_session, Post, Entry, FieldValue
import datetime

class Orchestrator:
    def __init__(self, vlm_client, scraper):
        self.vlm = vlm_client
        self.scraper = scraper
        self.db = get_session()

    def ingest_batch(self, scraped_items, city, priority=0):
        for raw in scraped_items:
            # 1. Deduplication via Shortcode
            if self.db.query(Post).filter_by(shortcode=raw.shortcode).first():
                continue

            # 2. VLM Contextual Reasoning (Splitting Carousels)
            leads = self.vlm.analyze(raw.image_urls, raw.caption, "", [])
            
            # 3. Relational Mapping (Option B: Grouped Leads)
            post = Post(
                shortcode=raw.shortcode,
                city=city,
                image_paths=raw.image_urls,
                raw_metadata=raw.raw_json
            )
            self.db.add(post)
            
            for lead_data in leads:
                if lead_data.get('is_worthless'): continue
                
                entry = Entry(post_parent=post, state='PENDING', priority=priority)
                self.db.add(entry)
                
                # Dynamic Field Extraction
                for key, val in lead_data.items():
                    if key in ['is_worthless', 'confidence']: continue
                    fv = FieldValue(
                        entry_parent=entry,
                        field_key=key,
                        value=str(val),
                        meta={"superior": "AI", "conf": lead_data.get('confidence', 0)}
                    )
                    self.db.add(fv)
            
            self.db.commit()
