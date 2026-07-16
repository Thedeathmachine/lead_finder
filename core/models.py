from pydantic import BaseModel
from typing import List, Optional, Dict

class VLMLeadOutput(BaseModel):
    name: str
    price: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None
    location: Optional[str] = None
    booking_link: Optional[str] = None
    is_worthless: bool = False
    confidence: float
    secondary_hosts: List[Dict[str, str]] = []

class ScraperRawResult(BaseModel):
    shortcode: str
    image_urls: List[str]
    caption: str
    account_handle: str
    raw_json: Dict
