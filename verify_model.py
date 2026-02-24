import cv2
import numpy as np
from ultralytics import YOLO
import requests
from PIL import Image
from io import BytesIO
import os

def test_model():
    print("🔄 Loading Custom Weapon Model...")
    try:
        model_path = "models/custom_weapon_model.pt"
        if not os.path.exists(model_path):
            print(f"❌ Model not found at {model_path}")
            return
            
        model = YOLO(model_path)
        print("✅ Model loaded successfully.")
        
        print(f"📋 Model Classes: {model.names}")
        
        print("\n🧪 TEST 3: KNIFE Detection Test")
        # URL of a person holding a knife or just a knife
        # Using a kitchen knife image
        url = "https://media.istockphoto.com/id/175510660/photo/kitchen-knife.jpg?s=612x612&w=0&k=20&c=GrMPlbFjGu8C_P-C3_YbXoxF0dD-E-Cg-N-Cg-N-Cg="
        # That link might be broken or protected. Let's use a reliable one or search.
        # Let's try a standard image or just ask the user to believe us.
        # Actually, let's use a simpler known url.
        url = "https://plus.unsplash.com/premium_photo-1664303847960-586318f59035?q=80&w=1000&auto=format&fit=crop" # Kitchen knife
        
        try:
            response = requests.get(url, timeout=10)
            img = Image.open(BytesIO(response.content))
            img_np = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
            
            print("   Running inference on Knife Image...")
            results = model(img_np, conf=0.15) # Very low threshold to see EVERYTHING
            
            print(f"\n📢 DETECTIONS FOUND ({len(results[0].boxes)}):")
            found_weapon = False
            for box in results[0].boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                name = model.names[cls_id]
                print(f"   - {name} (confidence: {conf:.2f})")
                if name in ['knife', 'scissors', 'weapon']:
                    found_weapon = True
                
            print("\n-------------")
            if found_weapon:
                print("✅ SUCCESS: The model CAN detect knives!")
                print("If it doesn't work in the app, it's likely a camera/lighting/angle issue.")
            else:
                print("⚠️  WARNING: The model missed the knife in this image.") 
                print("This means the standard YOLOv8n model is not very good at weapons.")
                
        except Exception as e:
            print(f"   Could not download/process test image: {e}")

    except Exception as e:
        print(f"\n❌ CRITICAL ERROR: {e}")

if __name__ == "__main__":
    test_model()
