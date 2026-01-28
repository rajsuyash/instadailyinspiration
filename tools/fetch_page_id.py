import sys
import os

# Ensure we can import modules from parent dir
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules import instagram_client

def fetch():
    print("Fetching Page ID...")
    page_id = instagram_client.get_page_id()
    if page_id:
        print(f"\nSUCCESS: Your Page ID is: {page_id}")
        print("Please copy this ID and provide it to the bot, or the bot will use it automatically via 'get_page_id()' call locally.")
    else:
        print("\nFAILURE: Could not fetch Page ID. Check access token permissions or if you have a Facebook Page linked.")

if __name__ == "__main__":
    fetch()
