
from ultralytics import YOLO
import sys

def verify_classes():
    print("🔍 Verifying Model Capabilities...")
    
    # 1. Load the model (Standard YOLOv8n)
    try:
        model = YOLO("yolov8n.pt")
        print(f"✅ Model Loaded: {model.model_name}")
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        return

    # 2. Get all supported classes
    classes = model.names
    print(f"ℹ️  Total Classes Supported: {len(classes)}")
    
    # 3. Check for specific weapon terms
    weapon_terms = ['gun', 'pistol', 'rifle', 'firearm', 'handgun', 'knife', 'scissors', 'bat']
    found_weapons = []
    
    print("\n🧐 Checking for Weapons:")
    for term in weapon_terms:
        # Check if any class name contains the term
        matches = [name for id, name in classes.items() if term in name.lower()]
        if matches:
            print(f"   ✅ FOUND '{term}': {matches}")
            found_weapons.extend(matches)
        else:
            print(f"   ❌ MISSING '{term}'")

    if not any(w in ['gun', 'pistol', 'rifle'] for w in found_weapons):
        print("\n⚠️  CONCLUSION: This model CANNOT detect guns.")
        print("   It is the standard COCO model. You MUST train a custom model for gun detection.")
    else:
        print("\n✅ CONCLUSION: This model CAN detect guns!")

if __name__ == "__main__":
    verify_classes()
