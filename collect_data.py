import pandas as pd
from googleapiclient.discovery import build
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")
youtube = build("youtube", "v3", developerKey = API_KEY)

#Video IDs for relevant videos to Canadian Grand Prix
CANADA_VIDEO_IDS = [
    "QrRh2vOJQbw",
    "rjLDgDc0td4",
    "BJlQRWjTKR0",
    "l3aB-W19bnc",
    "d2urQDKqZhU",
    "eHf3ZKK-vIw"
]

#Video IDs for relevant videos to Miami Grand Prix
MIAMI_VIDEO_IDS = [
    "1mrLb_uRO9s",
    "zV_UPEsZl-s",
    "0XlphgCNbwQ",
    "83GJM1S0FnE",
    "5gYys4GL7S0"
]

def get_comments(video_id):
    comments = []
    request = youtube.commentThreads().list(
        part = "snippet",
        videoId = video_id,
        maxResults = 100,
        textFormat = "plainText"
    )
    while request:
        response = request.execute()
        for item in response["items"]:
            comment = item["snippet"]["topLevelComment"]["snippet"]
            comments.append({
                "video_id": video_id,
                "text": comment["textDisplay"],
                "likes": comment["likeCount"]
            })
        request = youtube.commentThreads().list_next(request, response)
    return comments

all_comments = []

for vid_id in CANADA_VIDEO_IDS:
    print(f"Fetching comments for video: {vid_id}")
    comments = get_comments(vid_id)
    all_comments.extend(comments)
    print(f"    Got {len(comments)} comments")

for vid_id in MIAMI_VIDEO_IDS:
    print(f"Fetching comments for video: {vid_id}")
    comments = get_comments(vid_id)
    all_comments.extend(comments)
    print(f"    Got {len(comments)} comments")

canada_df = pd.DataFrame([c for c in all_comments if c["video_id"] in CANADA_VIDEO_IDS])
miami_df = pd.DataFrame([c for c in all_comments if c["video_id"] in MIAMI_VIDEO_IDS])

canada_df.to_csv("canadian_gp_comments.csv", index=False)
miami_df.to_csv("miami_gp_comments.csv", index=False)

print(f"\nCanada: {len(canada_df)} comments across {canada_df['video_id'].nunique()} videos")
print(f"Miami: {len(miami_df)} comments across {miami_df['video_id'].nunique()} videos")