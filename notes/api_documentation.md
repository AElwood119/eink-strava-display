# Strava API

Official documentation: https://developers.strava.com/docs/getting-started/

## 1.0 Configuration

To get started with the API, you must first create a Strava account and configure an API application.

### 1.1 Creating a Strava API Application

1. If you do not already have an account, create one at https://www.strava.com/register.
2. After logging in, go to https://www.strava.com/settings/api and create an application. Note: A Strava subscription is required to create an application.
3. Name your application (e.g. E-Ink Strava Dashboard).
4. Set the Authorization Callback Domain to `localhost`.
5. Locate your Client ID and Client Secret.

### 1.2 Environment Variables

Create a file called `.env` in the root directory of the project containing the following variables:

- `STRAVA_CLIENT_ID=your_client_id`
- `STRAVA_CLIENT_SECRET=your_client_secret`
- `STRAVA_REDIRECT_URI=http://127.0.0.1:5000/authorised`

The application uses the `python-dotenv` library to load these variables.

### 1.3 Security

The following files contain sensitive information and must not be committed to version control:

- `.env`
- `strava_token.json`
- `activity_responses.json`
- Temporary files containing authentication or personal activity data.

These files should be excluded using `.gitignore`.

## 2.0 Authentication and Token Refresh

### 2.1 Initial Authentication

The application uses OAuth 2.0 to obtain permission to access an athlete's Strava activity data.

To authenticate for the first time:

1. Ensure the `.env` file has been configured correctly.
2. Run `python auth_app.py`.
3. Open http://127.0.0.1:5000 in a web browser.
4. Select the option to connect to Strava.
5. Sign in to your Strava account and grant the requested permissions.
6. Strava redirects the browser to the local application's callback endpoint.
7. The application exchanges the authorisation code for authentication tokens and saves them locally.

Once initial authentication is complete, routine operation should not require further manual authorisation unless access is revoked or the stored authentication credentials become invalid.

### 2.2 Authentication Tokens

The authentication process provides the application with the following important information:

| Field           | Description                                                                             |
| --------------- | --------------------------------------------------------------------------------------- |
| `access_token`  | Token used to authorise API requests.                                                   |
| `refresh_token` | Token used to request new authentication tokens without requiring manual authorisation. |
| `expires_at`    | Unix timestamp indicating when the access token expires.                                |
| `expires_in`    | Remaining access token lifetime in seconds at the time of the response.                 |

### 2.3 Automatic Token Refreshing

Automatic token management is implemented within `token_manager.py`.

Before requesting activity data, the application calls `get_valid_access_token()` to obtain a valid access token.

The function performs the following operations:

1. Load the stored authentication data.
2. Check whether the access token has expired or will expire within the next 60 seconds.
3. Return the existing access token if renewal is not required.
4. Request new authentication tokens if renewal is required.
5. Save the newly issued authentication data using atomic file replacement.
6. Return the new access token.

If authentication data cannot be loaded, refreshed or saved successfully, the function returns `None`.

Further technical information regarding token management and atomic file replacement can be found in `token_handling.md`.

### 2.4 Authentication Scope

The application requests the `activity:read` permission to retrieve athlete activity data.

Activities with visibility restricted to "Only You" require the additional `activity:read_all` permission. This is not currently included in the application's authentication scope.

## 3.0 API Endpoints

### 3.1 Athlete Information and Authentication Verification

### 3.2 Activity Retrieval

### 3.3 Authentication Token Refresh

### 3.4 Pagination and Historical Activity Retrieval

### 3.5 API Rate Limits

## 4.0 Activity Data Management

### 4.1 Activity Data Structure

### 4.2 Local JSON Storage

### 4.3 Atomic File Replacement

### 4.4 Duplicate Activity Prevention

### 4.5 Historical Activity Retrieval and Incremental Synchronisation

## 5.0 Error Handling

### 5.1 HTTP Response Handling

### 5.2 Network Connection Failures

### 5.3 Request Timeouts

### 5.4 Invalid JSON Responses

### 5.5 Authentication Failures

### 5.6 Known Limitations

## 6.0 Application Usage

### 6.1 Initial Setup

### 6.2 Running the Application

### 6.3 Verifying Successful Operation

### 6.4 Troubleshooting

## 7.0 References

- Strava Getting Started: https://developers.strava.com/docs/getting-started/
- Strava API Reference: https://developers.strava.com/docs/reference/
- Strava Authentication: https://developers.strava.com/docs/authentication/
- Strava API Rate Limits: https://developers.strava.com/docs/rate-limits/