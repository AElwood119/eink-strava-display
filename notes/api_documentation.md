# Strava API

Link: https://developers.strava.com/docs/getting-started/ 

## 1.0 Configuration
To get started with the API you must first create an account and set up an app within your account. To do so, follow these steps:

1. If you do not already have an account, create one at https://www.strava.com/register.
2. After you are logged in, go to https://www.strava.com/settings/api and create an app. Note: A Strava subscription is required.
3. You should see the “My API Application” page now. Name your app (e.g. E-Ink Strava Dashboard).
4. Record the following information in file called ```.env``` file. **DO NOT SHARE**
   - Client ID
   - Client Secret

## 2.0 Authentication and Token Refresh

### 2.1 Authentication
To authenticate for the first time, run ```auth_app.py```. This will open a local port on http://127.0.0.1:5000 which can be used to authenticate. Copy this address to the browser and open the webpage where you will be prompted to sign in to your Strava account. A 