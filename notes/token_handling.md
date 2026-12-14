# Token Handling

## Refreshing Token
Each access token will expire at a given time (`expires_at`). In order to ensure that the current token is valid, before attempting to request data using the API we must check that it has not expired or is not about to expire in the next 60 seconds. To do this check, I have implemented a function called `is_token_expired()` and if the output of `is_token_expired()` is `True`, the function `refresh_access_token(refresh_token)` should be run to generate a new token. This function takens in a refresh token (`refresh_token`) and will return a dictionary of data containing the response from the API after requesting a new access_token.

## Saving Token
The data associated with an access token must be saved so that it can be used to request information from the API. The location for this should be secure and reliable (i.e. minimise the risk of corruption or data loss as that will require the user to authenticate themselves manually again). The function `save_token()` serves this function. To avoid a file ending up in an inconsistent state due to an unexpected interruption (e.g. power outage) in the middle of the data being saved we will use atomic file replacement.

### Atomic File Replacement
The theory behing atomic file replacement is as follows:
1. Generate a new file and save new data in it temporarily.
2. Once saved successfully, move the file to replace the current token file, hence removing any old token data.

This means that if there is an interruption during the process, on the new data is lost and the old data still remains which avoids a total loss of any file containing a token. 

The pseudo code for this function is:

open temp_token_file
write token_data to temp_token_file
close temp_token_file

if temp_token_file written successfully
    replace token_file with temp_token_file using `os.replace()`

Atomic file replacement reduces the risk of file corruption but does not guarantee that valid authentication data will always be retained. If Strava issues a new refresh token and invalidates the previous one before the new token is successfully saved, an unexpected interruption could result in the loss of valid authentication credentials.

## `load_token()`
