# Gmail Cleaner

A Python script that automatically finds and removes emails older than one year from your Gmail inbox.

## Why I Built This

Cleaning out a Gmail inbox manually is tedious. Gmail only lets you select one page at a time and gives you no way to filter deletions by date. With 13,000+ emails piling up I built this script to automate the whole process. Now my inbox only contains emails from the past year.

## What It Does

- Connects to your Gmail account securely using OAuth 2.0
- Searches for all emails older than 365 days
- Displays a count of what it found before doing anything
- Asks for confirmation before making any changes
- Moves all matching emails to trash in batches

## Built With

- Python 3
- Gmail API
- Google OAuth 2.0

## Setup

1. Clone this repo
2. Install dependencies:
```
   pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client
```
3. Add your `credentials.json` from Google Cloud Console
4. Run authentication:
```
   python auth.py
```
5. Run the cleaner:
```
   python cleaner.py
```

## Note
`credentials.json` and `token.json` are excluded from this repo for security. You will need to set up your own Google Cloud project and OAuth credentials.
