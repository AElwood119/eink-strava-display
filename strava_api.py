import json
import requests
import os
import time

# URL to request activity data from Strava API

activity_request_url = "https://www.strava.com/api/v3/athlete/activities"

def get_activities(access_token):
    
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.get(url=activity_request_url, headers=headers)
    if response.status_code == 200:
        print("RESPONSE: \n", response.json)
        # Successful response returns the json data.
        return response.json()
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
    
def get_latest_activity(access_token):
    activities = get_activities(access_token)
    if activities:
        latest_activity = activities[0]
        return latest_activity
    else:
        return None