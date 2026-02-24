import requests
import os
from pathlib import Path

def download_file(url, target_path):
    print(f"📥 Downloading pre-trained model from: {url}")
    print(f"   Target: {target_path}")
    
    try:
        response = requests.get(url, stream=True)
        # Check if the response is actually valid (not 404)
        if response.status_code != 200:
            print(f"❌ Failed with status code: {response.status_code}")
            return False
            
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(target_path, 'wb') as f:
            total_size = int(response.headers.get('content-length', 0))
            downloaded = 0
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        percent = (downloaded / total_size) * 100
                        print(f"   Progress: {percent:.1f}%", end='\r')
        
        print("\n✅ Download complete!")
        return True
    except Exception as e:
        print(f"\n❌ Download failed: {e}")
        return False

def main():
    TARGET_PATH = Path("models/custom_weapon_model.pt")
    
    # List of potential model URLs to try
    URLS = [
        # Try a different repo
        "https://github.com/Kushank12/Weapon-Detection/raw/main/yolov8n.pt", 
        # Fallback to a general object detection one just to test download logic if needed, but let's try weapon ones
        "https://github.com/mohamedamineWK/Weapon-Detection-YoloV8/raw/main/runs/detect/train/weights/best.pt",
        # Another one
        "https://github.com/agoel99/YOLOv8-Weapon-Detection/raw/main/best.pt"
    ]
    
    print("🔫 SentinelAI - Model Downloader (Retry)")
    print("========================================")
    
    success = False
    for url in URLS:
        print(f"\n🔄 Trying source: {url}")
        if download_file(url, TARGET_PATH):
            success = True
            break
            
    if success:
        print("\n🎉 SETUP COMPLETE!")
        print("Now you just need to update your .env file:")
        print(f"   YOLO_MODEL_PATH=./models/custom_weapon_model.pt")
        print("   YOLO_CONFIDENCE_THRESHOLD=0.30")
        print("\nThen restart your backend.")
    else:
        print("\n❌ All download attempts failed.")
        print("Please train your own model using scripts/train_weapon_model.py")

if __name__ == "__main__":
    main()
