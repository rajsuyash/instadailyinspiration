import sys
import os
import requests
import json

# Ensure we can import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def debug_connection():
    print("=== Instagram Connection Debugger ===")
    
    if not config.INSTAGRAM_ACCESS_TOKEN:
        print("Error: No Access Token found in config.")
        return

    # 1. Inspect Token Debug Info (requires app secret usually, but we can check /me/permissions if possible, or just list accounts)
    print("\n1. Listing All Pages and Linked Accounts...")
    
    url = f"https://graph.facebook.com/v19.0/me/accounts?fields=name,id,instagram_business_account,access_token&access_token={config.INSTAGRAM_ACCESS_TOKEN}"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if "error" in data:
            print(f"API Error: {data['error']['message']}")
            print(f"Type: {data['error']['type']}")
            return

        if "data" not in data:
            print("No data returned.")
            return

        print(f"Found {len(data['data'])} Page(s).")
        
        found_linked_account = False
        
        for page in data['data']:
            print(f"\n- Page Name: {page['name']}")
            print(f"  Page ID: {page['id']}")
            
            if "instagram_business_account" in page:
                ig_account = page['instagram_business_account']
                print(f"  [SUCCESS] Linked Instagram Account found!")
                print(f"  IG Business ID: {ig_account.get('id')}")
                found_linked_account = True
            else:
                print(f"  [WARNING] No Instagram Business Account linked in API response.")
                print("  Possible reasons: Token missing 'instagram_basic' permission, or link is personal/creator not business?")

        if not found_linked_account:
            print("\n--- DIAGNOSIS ---")
            print("The API cannot see any linked Instagram accounts.")
            print("Troubleshooting steps:")
            print("1. Ensure your Instagram account is a 'Business' or 'Creator' account (not Personal).")
            print("2. Ensure the Access Token includes the 'instagram_basic' and 'pages_show_list' permissions.")
            print("3. Re-generate the Access Token, ensuring you select BOTH the Facebook Page AND the Instagram Account during the login flow.")

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    debug_connection()
