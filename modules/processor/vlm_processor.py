import random
import re

def parse_to_custom_syntax(raw_date_str: str) -> str:
    """
    Intermediary parser to normalize varied VLM output strings 
    into the strict target format: day/day, date/date month
    """
    text = raw_date_str.lower().strip()
    
    # Simple lookup maps for days and months
    days_map = {'monday': 'mon', 'tuesday': 'tue', 'wednesday': 'wed', 'thursday': 'thu', 'friday': 'fri', 'saturday': 'sat', 'sunday': 'sun'}
    months = ['july', 'august', 'september', 'october', 'november', 'december', 'january', 'february', 'march', 'april', 'may', 'june']
    
    # Find which month matches
    found_month = "july" # default fallback
    for m in months:
        if m in text or m[:3] in text:
            found_month = m
            break
            
    # Extract all standalone integers/numbers for dates (e.g., "13th & 14th" -> ['13', '14'])
    date_digits = re.findall(r'\b\d+\b', text)
    
    # Detect days of the week present in string
    found_days = []
    for full_day, short_day in days_map.items():
        if full_day in text or short_day in text:
            found_days.append(short_day)
            
    # Reconstruct based on constraints
    if len(date_digits) >= 2 and len(found_days) >= 2:
        # Handle structural choice between separation operators (/ vs -)
        separator = "-" if "-" in text or "to" in text else "/"
        return f"{found_days[0]}{separator}{found_days[1]}, {date_digits[0]}{separator}{date_digits[1]} {found_month}"
    elif len(date_digits) >= 1 and len(found_days) >= 1:
        return f"{found_days[0]}, {date_digits[0]} {found_month}"
    
    # Return pristine lowercase text if fallback structural match fails
    return text

class WorkshopExtraction:
    def __init__(self, workshop_name, category, date, time, price, location, confidence=0.95):
        self.workshop_name = workshop_name
        self.category = category
        self.date = date
        self.time = time
        self.price = price
        self.location = location
        self.confidence = confidence

class MockVLMProcessor:
    def extract_event_data(self, image_path: str, caption_hint: str) -> WorkshopExtraction:
        names = ["Sourdough Baking Masterclass", "Fluid Art Workshop", "Pottery & Clay Basics"]
        categories = ["Cooking", "Art & Craft", "Design"]
        venues = ["Koramangala Social", "Cyber Hub Social", "The Creative Studio"]
        prices = ["按299", "₹499", "₹999"]
        
        # Simulating messy or varied VLM text strings to test the parser
        raw_vlm_date_examples = [
            "Saturday and Sunday, July 13th & 14th",
            "Happening this Saturday, 13 July 2026",
            "Weekend batch Saturday-Sunday July 25 to 26",
            "Friday night through Sunday July 17-19"
        ]
        
        raw_vlm_time_examples = ["3 to 5 pm", "4/6 pm", "5 pm onwards"]
        
        # Route the messy date string through the intermediary parsing tool
        processed_date = parse_to_custom_syntax(random.choice(raw_vlm_date_examples))
        
        return WorkshopExtraction(
            workshop_name=random.choice(names),
            category=random.choice(categories),
            date=processed_date,
            time=random.choice(raw_vlm_time_examples),
            price=random.choice(prices),
            location=random.choice(venues),
            confidence=0.95
        )
