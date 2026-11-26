import os
import pickle

from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def youtube_authenticate():
    credentials = None

    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            credentials = pickle.load(token)

    if credentials:
        if credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        elif not credentials.valid:
            credentials = None

    if credentials is None:
        flow = InstalledAppFlow.from_client_secrets_file(
            "client_secret.json",
            SCOPES
        )

        credentials = flow.run_local_server(port=0)

        with open("token.pickle", "wb") as token:
            pickle.dump(credentials, token)

    return build("youtube", "v3", credentials=credentials)


def upload_video(video_file, title, description, thumbnail_file=None):

    youtube = youtube_authenticate()

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": description,
                "tags": [
                    "India News",
                    "Breaking News",
                    "Daily News",
                    "Latest News",
                    "Technology"
                ],
                "categoryId": "25"
            },
            "status": {
                "privacyStatus": "private"
            }
        },
        media_body=MediaFileUpload(
            video_file,
            chunksize=-1,
            resumable=True
        )
    )

    print("Uploading video...")

    response = None

    while response is None:
        status, response = request.next_chunk()

        if status:
            print(f"Upload Progress: {int(status.progress() * 100)}%")

    video_id = response["id"]

    print("✅ Video uploaded successfully!")
    print("Video ID:", video_id)

    if thumbnail_file and os.path.exists(thumbnail_file):
        try:
            youtube.thumbnails().set(
                videoId=video_id,
                media_body=MediaFileUpload(thumbnail_file)
            ).execute()

            print("✅ Thumbnail uploaded successfully!")

        except Exception as e:
            print("⚠ Thumbnail upload skipped.")
            print(e)

    print("🎉 Upload completed successfully!")


if __name__ == "__main__":

    upload_video(
        video_file="output/news_video.mp4",
        title="🇮🇳 Today's India News | Daily News Update",
        description="""
Welcome to Today's India News!

Stay updated with the latest national headlines, politics, business, technology, sports, and more.

👍 Like
💬 Comment
📢 Share
🔔 Subscribe for daily India news updates.
""",
        thumbnail_file="thumbnails/news_thumbnail.jpg"
    )