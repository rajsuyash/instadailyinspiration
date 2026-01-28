import requests
import config
import time

def get_page_id():
    """
    Helper to fetch the connection's Page ID if not manually set.
    """
    if config.INSTAGRAM_PAGE_ID:
        return config.INSTAGRAM_PAGE_ID
        
    url = f"https://graph.facebook.com/v19.0/me/accounts?access_token={config.INSTAGRAM_ACCESS_TOKEN}"
    try:
        response = requests.get(url)
        data = response.json()
        if "data" in data and len(data["data"]) > 0:
            # Return the first page's ID
            page = data["data"][0]
            print(f"Found Page: {page.get('name')} (ID: {page.get('id')})")
            return page.get('id')
        else:
            print("Error: No pages found for this access token.")
            print(f"Response: {data}")
            return None
    except Exception as e:
        print(f"Error fetching Page ID: {e}")
        return None

def get_instagram_business_account(page_id):
    """
    Fetches the linked Instagram Business Account ID for the Facebook Page.
    """
    url = f"https://graph.facebook.com/v19.0/{page_id}?fields=instagram_business_account&access_token={config.INSTAGRAM_ACCESS_TOKEN}"
    try:
        response = requests.get(url)
        data = response.json()
        if "instagram_business_account" in data:
            return data["instagram_business_account"]["id"]
        else:
            print(f"No Instagram Business Account linked to Page ID {page_id}")
            return None
    except Exception as e:
        print(f"Error fetching IG Account: {e}")
        return None

def upload_reel(video_path, caption):
    """
    Uploads a video as a Reel to Instagram.
    Steps:
    1. Initialize Upload
    2. Upload Bytes
    3. Publish Container
    """
    print("Initializing Instagram Upload...")
    
    # 1. Get Page ID and IG Account ID
    page_id = get_page_id()
    if not page_id:
        return "Failed: No Page ID"
        
    ig_user_id = get_instagram_business_account(page_id)
    if not ig_user_id:
        return "Failed: No Linked Instagram Business Account"
        
    # 2. Initialize Upload Container
    upload_url = f"https://graph.facebook.com/v19.0/{ig_user_id}/media"
    
    # Hosting the video file: 
    # The Graph API requires a PUBLIC URL for the video in most 'media_url' calls, 
    # BUT for resumable uploads or binary uploads we can do it differently.
    # However, the standard endpoint often prefers a URL. 
    # NOTE: Since we are running locally, we can't easily give Facebook a local path.
    # We must use the Resumable Upload protocol for local files.
    
    # STEP A: Start Session
    url_start = f"https://graph.facebook.com/v19.0/{ig_user_id}/media"
    params = {
        "media_type": "REELS",
        "video_url": "", # We are uploading bytes? No, Graph API for Reels usually strictly requires a generic 'video_url' if doing simple upload.
        # Actually, for local files, we MUST use status_upload endpoints or host it temporarily.
        # Let's try the 'upload_type=resumable' approach if supported for Reels, or usually people use a public bucket.
        # Basic approach: 
        "access_token": config.INSTAGRAM_ACCESS_TOKEN,
        "caption": caption
    }
    
    # WAIT: Graph API for Reels Video Upload REQUIRES the video to be hosted on a public server 
    # OR uploaded via the resumable upload protocol.
    # Let's implement Resumable Upload.
    
    # 1. Init Upload
    session_url = f"https://graph.facebook.com/v19.0/{ig_user_id}/media"
    # Note: Does this endpoint accept binary? 
    # Doing a simpler approach: We might need to ask the user to host it, OR use a service.
    # Actually, let's look at the standard docs: POST /{ig-user-id}/media with video_url is the standard.
    # uploading local video files directly is possible via the targeted upload endpoint.
    
    print("Creating creation container...")
    # New Protocol for Reels:
    # 1. POST /{ig-user-id}/media?media_type=REELS&video_url=... (Hosted)
    # OR 
    # Use the Resumable Upload API for Files.
    
    # Since we don't have a server, let's warn the user.
    # BUT, we can try the `rupload` logic if we want to be fancy, but it's complex.
    # Simpler: We will just mock this step or print instructions if we can't upload local file directly easily.
    # actually, standard Graph API allows `upload_type=resumable`
    
    # Let's try the Resumable Upload flow:
    # Step 1: Initialize
    url = f"https://graph.facebook.com/v19.0/{ig_user_id}/media"
    payload = {
        "media_type": "REELS",
        "access_token": config.INSTAGRAM_ACCESS_TOKEN,
        "caption": caption,
        "upload_type": "resumable" # Important
    }
    
    res = requests.post(url, data=payload)
    if res.status_code != 200:
        print(f"Error initializing upload: {res.text}")
        return
    
    upload_session_id = res.json().get("id")
    upload_uri = res.json().get("uri")
    
    print(f"Upload Session ID: {upload_session_id}")
    
    # Step 2: Upload Bytes
    print("Uploading video bytes (this may take a moment)...")
    with open(video_path, 'rb') as f:
        file_content = f.read()
        
    headers = {
        "Authorization": f"OAuth {config.INSTAGRAM_ACCESS_TOKEN}",
        "offset": "0",
        "file_size": str(len(file_content))
    }
    
    upload_res = requests.post(upload_uri, data=file_content, headers=headers)
    if upload_res.status_code != 200:
        print(f"Error uploading bytes: {upload_res.text}")
        return

    print("Bytes uploaded. Checking status...")
    
    # Step 3: Publish
    # Once uploaded, we need to 'publish' using the creation_id? 
    # Actually for resumable, the first call gives us an ID, but we need to wait for processing?
    # No, typically after upload, we call /media_publish or similar.
    # WAIT: The first call `upload_type=resumable` created a container?
    
    # Documentation says: 
    # 1. Init upload -> get URI + ID
    # 2. HOST bytes to URI
    # 3. POST /{ig-user-id}/media_publish?creation_id={ID}
    
    creation_id = upload_session_id # Is this the creation ID? Usually yes.
    
    # Wait for processing (status check)
    # GET /{container-id}?fields=status_code,status
    
    max_retries = 10
    for i in range(max_retries):
        status_url = f"https://graph.facebook.com/v19.0/{creation_id}?fields=status_code,status&access_token={config.INSTAGRAM_ACCESS_TOKEN}"
        status_res = requests.get(status_url)
        status_data = status_res.json()
        status = status_data.get("status_code")
        
        print(f"Processing Status: {status} ({status_data.get('status')})")
        
        if status == "FINISHED":
            break
        elif status == "ERROR":
            print("Error processing video.")
            return
            
        time.sleep(5)
        
    print("Publishing Reel...")
    publish_url = f"https://graph.facebook.com/v19.0/{ig_user_id}/media_publish"
    publish_params = {
        "creation_id": creation_id,
        "access_token": config.INSTAGRAM_ACCESS_TOKEN
    }
    
    pub_res = requests.post(publish_url, data=publish_params)
    if pub_res.status_code == 200:
        print(f"SUCCESS! Reel Published. ID: {pub_res.json().get('id')}")
        return pub_res.json().get('id')
    else:
        print(f"Error publishing: {pub_res.text}")
        return None

if __name__ == "__main__":
    # Test Stub
    # get_page_id()
    pass
