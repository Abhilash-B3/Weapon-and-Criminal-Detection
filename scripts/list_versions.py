from roboflow import Roboflow
import os
from dotenv import load_dotenv

load_dotenv()

def list_versions():
    api_key = os.getenv("ROBOFLOW_API_KEY")
    rf = Roboflow(api_key=api_key)
    
    # Candidates: (workspace, project)
    candidates = [
        ("edi-detection", "weapon-yolo8-object-detection"),
        ("weapon-detect", "yolo-weapon-detection"),
        ("project10", "gun-knife"),
        ("roboflow-universe-projects", "knives-dataset"), # Fallback
    ]
    
    for workspace_id, project_id in candidates:
        print(f"\n🔍 Checking project: {workspace_id}/{project_id}")
        try:
            project = rf.workspace(workspace_id).project(project_id)
            versions = project.versions()
            print(f"   ✅ Found {len(versions)} versions!")
            for v in versions:
                print(f"      - v{v.version}: {v.id} (Images: {v.images})")
        except Exception as e:
            print(f"   ❌ Access Failed: {e}")

if __name__ == "__main__":
    list_versions()
