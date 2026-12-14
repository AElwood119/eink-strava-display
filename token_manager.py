import json
import requests
from dotenv import load_dotenv
import os

### Read the .env file
load_dotenv()

# Get credentials from .env
CLIENT_ID = os.getenv("STRAVA_CLIENT_ID")
CLIENT_SECRET = os.getenv("STRAVA_CLIENT_SECRET")

def refresh_access_token(refresh_token):
    refresh_url = (
        "https://www.strava.com/api/v3/oauth/token"
    )
    try:
        refresh_req_response = requests.post(
            refresh_url,
            data = {
                "client_id" : CLIENT_ID,
                "client_secret" : CLIENT_SECRET,
                "grant_type" : "refresh_token",
                "refresh_token" : refresh_token,
            }, 
            timeout=10
            )
    except requests.exceptions.Timeout:
        print("Request for refresh token failed on timeout.")
        return None

    except requests.exceptions.ConnectionError:
        print("Could not connect.")
        return None
        
    
    if refresh_req_response.status_code == 200:
        new_refresh_token_data = refresh_req_response.json()
        return new_refresh_token_data
    else:
        return None

required_keys = ["access_token", "refresh_token", "expires_at"]

def load_token(token_file):
    try: 
        with open(token_file, "r") as f:
            token = json.load(f)
    except FileNotFoundError:
        print("Token file file not found.")
        return None
    except json.JSONDecodeError:
        print("Token file corrupt or incomplete.")
        return None       
    
    if not token:
        print("Token file is empty.")
        return None
    elif not isinstance(token, dict):
        print("Token file is not a dictionary.")
        return None
    elif not all(key in token for key in required_keys):
        print("Token file is missing a required information.")
        return None
    else:
        return token

def save_token(token_data, token_file):
    temp_file = token_file + ".tmp"
    try:
        with open(temp_file, "w") as f:
            json.dump(token_data, f, indent=2)
            print("Successfully saved new token to temp file")
        # Replace the old file
        os.replace(temp_file, token_file)
        return True
    except (TypeError, OSError) as e:
        print(f"Failed to save JSON: {e}")
        return False

if __name__ == "__main__":
    test_result = load_token("test_token_file.json")
    print(test_result)