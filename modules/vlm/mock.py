from modules.vlm.base import BaseVLM


class MockVLM(BaseVLM):

    def extract(self, image=None, source_data=None):

        return {
            "event_name": "Pottery Workshop",
            "category": "Workshop",
            "date": "20 July 2026",
            "time": "4 PM",
            "venue": "XYZ Studio",
            "city": "Kolkata",
            "price": "₹500",
            "host_name": "Pottery Studio",
            "confidence": 0.92
        }
