import requests
from strava_api import handle_api_response

# Create a fictitious empty respone.
response = requests.Response()
response.status_code = 600
response._content = b'{"distance" : 1000}'

# Tests
print(handle_api_response(response))