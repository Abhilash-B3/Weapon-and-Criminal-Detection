import asyncio
import os
import sys
import logging
from dotenv import load_dotenv

# Configure logging to see output
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger("sentinel")

# Add project root to path so imports work
current_dir = os.getcwd()
sys.path.append(current_dir)
if 'threat' not in current_dir:
    sys.path.append(os.path.join(current_dir, 'threat'))

# Load environment variables
load_dotenv()

async def test_alert_flow():
    print("\n🔬 TESTING WEAPON ALERT LOGIC...")
    
    try:
        # Import the engine (this initializes it)
        from backend.services.dl_threat_engine import dl_threat_engine
        from backend.services.telegram_service import telegram_service
        
        print(f"   Telegram Enabled in Config: {telegram_service.enabled}")
        print(f"   Weapon Alert Cooldown: {dl_threat_engine.weapon_alert_cooldown} seconds")
        
        # Reset cooldown manually to ensure test runs
        dl_threat_engine.last_weapon_alert_time = 0
        
        print("\n🚀 SIMULATING KNIFE DETECTION...")
        # Simulate sending a weapon alert
        await dl_threat_engine.send_weapon_alert_telegram(
            weapon_type="TEST_KNIFE",
            confidence=0.99,
            location="Simulation Script"
        )
        
        print("\n✅ Simulation complete.")
        print("   If you received a Telegram message saying 'TEST_KNIFE Detected', then:")
        print("   -> The ALERT SYSTEM is working perfectly.")
        print("   -> The problem is the AI MODEL is not seeing the real knife.")
        
    except Exception as e:
        print(f"\n❌ ERROR in test script: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    # Fix for Windows asyncio loop
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        
    asyncio.run(test_alert_flow())
