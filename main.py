# Python libraries
import os

# Custom files
import auth_app
from token_manager import *
from strava_api import *

### Main Strava E-Ink Dashboard Script ###

token_file = "strava_token.json"
activity_file = "activity_data.json"

# First: Authenticate
if os.path.exists(token_file):
    # Get a valid access token
    access_token = get_valid_access_token(token_file)
    if check_authentication(access_token=access_token):
        print("Authentiction good!")
        new_activities = get_activities(access_token)
        latest_activity = get_latest_activity(new_activities)
        if latest_activity:
            print(latest_activity["start_date"])
            print(latest_activity["distance"])
            print(latest_activity["average_speed"])
            
    # Save the activities    
    if save_activities(new_activities, activity_file):
        print("Activities Saved!")  
    else:
        print("Activites not saved!")
else:
    # Run the auth app to get the user to authorise connection.
    print("No token file detected. User authorisation required!")
    x=0
    