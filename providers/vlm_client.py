import requests
import base64
import os
import random
from core.models import VLMLeadOutput

class VLMClient:
    def __init__(self, endpoint="http://127.0.0.1:8080", provider_type="LOCAL_QWEN"):
        self.endpoint = f"{endpoint}/completion"
        self.provider_type = provider_type

    def analyze(self, image_paths, caption, bio, field_defs):
        if self.provider_type == "MOCK":
            return self._mock_analysis(caption)
        
        # Binary-to-Base64 conversion for the C++ Sidecar IPC
        img_data = []
        for path in image_paths:
            if os.path.exists(path):
                with open(path, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode("utf-8")
                    img_data.append({"data": b64, "id": len(img_data)})
        
        prompt = f"Extract workshop data. Context: {caption} {bio}. JSON output only."
        payload = {
            "prompt": prompt,
            "image_data": img_data,
            "json_schema": {"type": "object", "properties": {"workshops": {"type": "array"}}},
            "stream": False,
            "temperature": 0.2
        }
        
        try:
            res = requests.post(self.endpoint, json=payload, timeout=120)
            # The Orchestrator will cast this to VLMLeadOutput pydantic models
            return res.json().get("content", [])
        except Exception as e:
            print(f"VLM IPC Failure: {e}")
            return []

    def _mock_analysis(self, caption):
        """Semi-random generator for phone testing/sandbox"""
        return [{
            "name": f"Mock Workshop: {caption[:20]}",
            "price": str(random.randint(500, 2000)),
            "date": "Coming Soon",
            "confidence": 0.95,
            "is_worthless": False
        }]
