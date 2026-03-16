from auth import get_gmail_service  # Our helper that logs in to Gmail
from datetime import datetime, timedelta  # Used to calculate the cutoff date


def get_emails_older_than(service, days=365):
    """
    Return a list of Gmail message objects older than the given number of days.

    This function:
    1. Calculates a date 'days' ago.
    2. Builds a Gmail search query for messages before that date.
    3. Uses the Gmail API to fetch *all* matching messages, handling pagination.
    """

    # Calculate the cutoff date (today minus the number of days)
    cutoff_date = datetime.now() - timedelta(days=days)

    # Gmail API expects dates in YYYY/MM/DD format for 'before:' queries
    date_string = cutoff_date.strftime('%Y/%m/%d')

    # Gmail search query: "before:<date>"
    query = f'before:{date_string}'

    # This will hold all matching messages we find across pages
    messages = []
    # Gmail returns results in pages; this token tracks our position
    page_token = None

    # Keep requesting pages until Gmail stops giving us a nextPageToken
    while True:
        if page_token:
            # If we already have a page token, request the next page of results
            results = service.users().messages().list(
                userId='me',
                q=query,
                maxResults=500,      # Up to 500 messages per API call
                pageToken=page_token # Continue from where we left off
            ).execute()
        else:
            # First page: no pageToken yet
            results = service.users().messages().list(
                userId='me',
                q=query,
                maxResults=500
            ).execute()

        # Extract the list of messages from this page (may be empty)
        batch = results.get('messages', [])

        # Add this page's messages to our overall list
        messages.extend(batch)
        print(f"Found {len(messages)} emails so far...")

        # Check if there's another page of results
        page_token = results.get('nextPageToken')
        if not page_token:
            # No more pages; we're done
            break

    print(f"Total found: {len(messages)} emails older than {days} days")
    return messages


def trash_emails(service, messages):
    """
    Move each message in 'messages' to the Gmail trash.

    This does NOT permanently delete the messages yet; they will sit in the
    Trash folder until Gmail auto-deletes them or you empty the trash.
    """

    print(f"Trashing {len(messages)} emails...")
    trashed = 0  # Counter to track how many we've processed

    # Loop through each message object and call the Gmail 'trash' endpoint
    for msg in messages:
        service.users().messages().trash(
            userId='me',
            id=msg['id']  # Each message dict contains its unique 'id'
        ).execute()
        trashed += 1

        # Every 50 messages, print a progress update so the user knows it's working
        if trashed % 50 == 0:
            print(f"Progress: {trashed}/{len(messages)}")

    print(f"Done! {trashed} emails moved to trash.")


if __name__ == '__main__':
    # Only run this block when the script is executed directly (not when imported)

    # 1. Get an authenticated Gmail API service using our helper in auth.py
    service = get_gmail_service()

    # 2. Find all emails older than the chosen number of days
    messages = get_emails_older_than(service, days=365)

    # 3. Ask the user to confirm before making any changes to their mailbox
    confirm = input(
        f"Found {len(messages)} emails. Move them all to trash? (yes/no): "
    )

    # 4. If the user types 'yes', move every matching email to the trash
    if confirm.lower() == 'yes':
        trash_emails(service, messages)
    else:
        # If the user types anything else, do nothing
        print("Cancelled. No emails were deleted.")