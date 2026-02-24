import asyncio
import aiohttp
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

async def test_telegram():
    print(f"🤖 Testing Telegram Bot Configuration...")
    print(f"   Token: {TOKEN[:5]}...{TOKEN[-5:] if TOKEN else 'None'}")
    print(f"   Chat ID: {CHAT_ID}")
    
    if not TOKEN or not CHAT_ID:
        print("❌ Error: Missing credentials in .env file")
        return

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": "🚨 **TEST ALERT**\n\nThis is a test message from SentinelAI.\nIf you see this, your Telegram configuration is CORRECT! ✅",
        "parse_mode": "Markdown"
    }
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=payload) as response:
                if response.status == 200:
                    print("\n✅ SUCCESS: Test message sent to Telegram!")
                    print("   Check your Telegram chat now.")
                else:
                    print(f"\n❌ FAILED: Telegram API returned status {response.status}")
                    print(f"   Response: {await response.text()}")
    except Exception as e:
        print(f"\n❌ ERROR: Connection failed - {e}")

if __name__ == "__main__":
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(test_telegram())
