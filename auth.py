import os  # Standard library for working with files and paths
from google.auth.transport.requests import Request  # Used to refresh expired credentials
from google.oauth2.credentials import Credentials  # Stores and loads OAuth2 credentials
from google_auth_oauthlib.flow import InstalledAppFlow  # Handles the OAuth2 browser flow
from googleapiclient.discovery import build  # Builds the Gmail API client

# Scopes define what level of access this app has to your Gmail.
# - 'gmail.readonly' lets the app read your email metadata and contents.
# - 'gmail.modify' lets the app mark messages as read, move to trash, etc.
SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.modify'
]


def get_gmail_service():
    """
    Create and return an authenticated Gmail API service object.

    Steps:
    1. Try to load existing credentials from 'token.json' (if you've logged in before).
    2. If there are no credentials, or they are invalid/expired:
       - Refresh them if possible using the refresh token, OR
       - Start a new browser-based OAuth flow using 'credentials.json'.
    3. Save the (new/refreshed) credentials back to 'token.json' for next time.
    4. Use the credentials to build and return a Gmail API service client.
    """

    creds = None  # This will hold your Gmail OAuth credentials

    # If a saved token file exists, load credentials from it
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If we have no credentials, or they are not valid, we need to fix that
    if not creds or not creds.valid:
        # If credentials exist and are just expired, try to refresh them silently
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # No valid credentials yet: start the OAuth consent flow in the browser
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json',  # Downloaded from Google Cloud Console
                SCOPES               # Requested permissions
            )
            # This opens a local browser window for the user to log in and grant access
            creds = flow.run_local_server(port=0)

        # Save the new or refreshed credentials so we don't have to log in again next time
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    # Build and return a Gmail API service client using the authenticated credentials
    return build('gmail', 'v1', credentials=creds)


if __name__ == '__main__':
    # If you run this file directly (not imported), just test that auth works
    service = get_gmail_service()
    print("Connected to Gmail successfully!")