import json
import requests
import os
import time

# URL to request activity data from Strava API

activity_request_url = "https://www.strava.com/api/v3/athlete/activities"
athlete_url = "https://www.strava.com/api/v3/athlete"

def get_activities(access_token):
    
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.get(url=activity_request_url, headers=headers)
    data = handle_api_response(response)
    
    if data:
        return data
    else:
        # Something went wrong so return None
        return None


def save_activities(activities):
    if activities:
        # activities = get_activities(access_token=access_token)
        with open("activity_responses.json", "w") as f:
            try:
                json.dump(activities, f, indent=2)
                return True
            except:
                return None
    else:
        print("No activites availble to save.")
        return None
    
def get_latest_activity(activities):
    """Gets the latest activity in a dictionary of activities.

    Args:
        activities (list): list of all activities and their data

    Returns:
        latest_activity (dict): dictionary containing all the data associated with the latest activity in the activities list
    """
    if activities:
        latest_activity = activities[0]
        return latest_activity
    else:
        print("Activities not a list")
        return None
    
def check_authentication(access_token):
    """Function to check whether authentication is successful 
    for a given access token.

    Args:
        access_token (str): access token string

    Returns:
        bool: True if the authentication is a success (response code == 200). 
              False if the authentication fails.  
    """
    try:
        headers = {"Authorization": f"Bearer {access_token}"}
        response = requests.get(
            url=athlete_url,
            headers=headers,
            timeout=10
            )
        data = handle_api_response(response)
    except requests.exceptions.ConnectionError:
        print("Connection Error")
        return False
    
    except requests.exceptions.Timeout:
            print("Request timeout.")
            return False
        
    if response.status_code == 200:
        return True
    else:
        return False

def handle_api_response(response):
    if response.status_code == 200:
        # Check the reponse can produce valid json 
        try:
            data = response.json()
            return data
            
        except requests.exceptions.JSONDecodeError:
            print("JSON Decode Error")
            return None
    
    elif response.status_code == 400:
        print("Bad request.")
        
    elif response.status_code == 401:
        print("Unauthorised")

    elif response.status_code == 403:
        print("Forbidden")
    
    elif response.status_code == 404:
        print("Not found")
    
    elif response.status_code == 429:
        print("API rate limit exceeded")
        
    elif response.status_code >= 500 and response.status_code <= 599:
        print("Strava server error")
        
    else:
        print(f"Unexpected error: {response.status_code}")
    
    return None

if __name__ == "__main__":
    print("Testing 'strava_api.py' file.")