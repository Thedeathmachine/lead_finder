from dataclasses import dataclass, asdict
from typing import Optional, Dict, Any

@dataclass
class ScraperOutput:
    """Strict internal format every scraper module must map to."""
    post_url: str
    image_url: str
    caption: str
    timestamp: str
    account_name: str
    follower_count: Optional[int] = None
    location_hint: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class VLMExtraction:
    """Strict internal format every Vision Model must output."""
    event_name: str
    category: str
    date: str
    time: str
    venue: str
    city: str
    price: str
    contact: str
    confidence: float

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
