from roboflow import Roboflow
import os
from dotenv import load_dotenv

load_dotenv()

def test_key():
    api_key = os.getenv("ROBOFLOW_API_KEY")
    print(f"🔑 Testing API Key: {api_key}")
    
    try:
        rf = Roboflow(api_key=api_key)
        
        # List all accessible workspaces (if library supports it or just current one)
        # The library usually authorizes against a workspace.
        # Let's try to get the default workspace name if possible?
        # There isn't a direct "list all workspaces" method easily exposed in basic usage, 
        # but rf.workspace() without args might return something or error.
        
        # Actually, let's try to just use a KNOWN public project that definitely works.
        # "roboflow-100" -> "weapons"
        # https://universe.roboflow.com/roboflow-100/weapons
        
        print("   Attempting to access 'roboflow-100/weapons'...")
        project = rf.workspace("roboflow-100").project("weapons")
        print("   ✅ Access successful!")
        
        versions = project.versions()
        print(f"   Found {len(versions)} versions.")
        for v in versions:
            print(f"   - {v.id}")
            
    except Exception as e:
        print(f"\n❌ Access Failed: {e}")
        # Try to see if we can access the user's own workspace?
        # We don't know its name.


if __name__ == "__main__":
    test_key()
