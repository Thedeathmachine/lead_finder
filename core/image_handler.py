import requests
import os
from PIL import Image
from io import BytesIO

class ImageProcessor:
    def __init__(self, target_dir="assets/images"):
        self.target_dir = os.path.expanduser(f"~/lead_finder_proto_copy/{target_dir}")
        os.makedirs(self.target_dir, exist_ok=True)

    def download_and_squezze(self, url, shortcode, idx):
        """Reduces JPEG quality to save Snapdragon cache and RAM"""
        try:
            res = requests.get(url, timeout=15)
            img = Image.open(BytesIO(res.content))
            if img.mode != 'RGB': img = img.convert('RGB')
            
            filename = f"{shortcode}_{idx}.jpg"
            path = os.path.join(self.target_dir, filename)
            img.save(path, "JPEG", quality=60, optimize=True)
            return path
        except Exception as e:
            print(f"I/O Error on image {shortcode}: {e}")
            return None
