
import os
import sys
from pathlib import Path

try:
    from ultralytics import YOLO
    from roboflow import Roboflow
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("❌ Dependencies missing. Please run: pip install -r requirements.txt")
    sys.exit(1)

# -------------------------------------------------------------------------
# Configuration
# -------------------------------------------------------------------------
# Roboflow Universe Dataset: Weapons (from Roboflow 100 benchmark)
# This dataset is verified to be public and accessible.
ROBOFLOW_WORKSPACE = "roboflow-100"
ROBOFLOW_PROJECT = "weapons" 
ROBOFLOW_VERSION = 2

MODEL_TYPE = "yolov8n.pt"
EPOCHS = 15
IMG_SIZE = 640
BATCH_SIZE = 16
# -------------------------------------------------------------------------

def find_data_yaml(start_path):
    """Recursively find data.yaml in the dataset directory."""
    for root, dirs, files in os.walk(start_path):
        if "data.yaml" in files:
            return os.path.join(root, "data.yaml")
    return None

def train_model():
    print(f"🔫 SentinelAI - Weapon Detection Model Trainer")
    print(f"=============================================")
    
    # 1. API Key Setup
    api_key = os.getenv("ROBOFLOW_API_KEY")
    if not api_key:
        print("\n⚠️  ROBOFLOW_API_KEY not found in environment variables.")
        # Try to load from local file if env var fails (fallback)
        env_path = Path(".env")
        if env_path.exists():
            print("   (Loading .env manually...)")
            load_dotenv(env_path)
            api_key = os.getenv("ROBOFLOW_API_KEY")
            
    if not api_key:
        print("❌ API Key is missing. Please add ROBOFLOW_API_KEY to your .env file.")
        sys.exit(1)
    
    # 2. Download Dataset
    print(f"\n📥 Downloading Dataset: {ROBOFLOW_WORKSPACE}/{ROBOFLOW_PROJECT} v{ROBOFLOW_VERSION}...")
    try:
        rf = Roboflow(api_key=api_key)
        
        # Check if dataset already exists to avoid re-downloading if corrupt
        # But Roboflow library handles this well usually.
        project = rf.workspace(ROBOFLOW_WORKSPACE).project(ROBOFLOW_PROJECT)
        dataset = project.version(ROBOFLOW_VERSION).download("yolov8")
        print(f"✅ Dataset downloaded to: {dataset.location}")
    except Exception as e:
        print(f"❌ Failed to download dataset: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

    # 3. Train YOLOv8 Model
    print(f"\n🚀 Starting Training ({EPOCHS} epochs)...")
    
    # Find data.yaml dynamically
    yaml_path = find_data_yaml(dataset.location)
    if not yaml_path:
        print(f"❌ Could not find data.yaml in {dataset.location}")
        # List dir to debug
        print(f"   Contents of {dataset.location}:")
        for root, dirs, files in os.walk(dataset.location):
            print(f"   - {root}: {files}")
        sys.exit(1)
        
    print(f"📄 Found configuration at: {yaml_path}")
    
    try:
        # Load a pre-trained model
        model = YOLO(MODEL_TYPE)
        
        # Train the model
        results = model.train(
            data=yaml_path, 
            epochs=EPOCHS, 
            imgsz=IMG_SIZE, 
            batch=BATCH_SIZE,
            name="sentinel_weapon_model"
        )
        
        print("\n✅ Training Complete!")
        
        # 4. Export & Instructions
        best_model_path = results.save_dir / "weights" / "best.pt"
        target_path = Path("models/custom_weapon_model.pt")
        
        # Copy to models dir
        if best_model_path.exists():
            target_path.parent.mkdir(parents=True, exist_ok=True)
            import shutil
            shutil.copy(best_model_path, target_path)
            print(f"💾 Model saved to: {target_path}")
            
            print("\n📝 Next Steps:")
            print("1. Update your .env file:")
            print(f"   YOLO_MODEL_PATH={target_path}")
            print("2. Restart the backend server.")
        else:
             print(f"⚠️  Could not find training output at {best_model_path}")
             
    except Exception as e:
        print(f"❌ Training failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    train_model()
