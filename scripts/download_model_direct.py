
import requests
import os
from pathlib import Path

def download_file(url, target_path):
    print(f"⬇️ Downloading model from: {url}")
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        target_path = Path(target_path)
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(target_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"✅ Model saved to: {target_path}")
        print(f"📊 Size: {target_path.stat().st_size / 1024 / 1024:.2f} MB")
        return True
    except Exception as e:
        print(f"❌ Download failed: {e}")
        return False

def main():
    # Candidate URLs for pre-trained weapon detection models
    urls = [
        "https://github.com/jztchl/realtime-weapon-detection/raw/main/best.pt",
        "https://github.com/jahongir7174/YOLOv8-pt/raw/main/weights/best.pt",
        "https://github.com/Melanie1001/Weapon-Detection/raw/main/best.pt"
    ]
    
    target_file = "models/custom_weapon_model.pt"
    
    for url in urls:
        print(f"\nTrying source: {url}")
        if download_file(url, target_file):
            print("\n🎉 Success! You can now run the backend.")
            return
            
    print("\n❌ All download attempts failed.")

if __name__ == "__main__":
    main()
