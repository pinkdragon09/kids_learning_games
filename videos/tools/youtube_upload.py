"""Upload a video's out/<name>.mp4 to YouTube with the metadata in youtube.json.

usage: youtube_upload.py <video_dir> --client-secret client_secret.json
        --privacy private|unlisted|public --made-for-kids yes|no
Signs in once in the browser (token saved next to the client secret).
Sets status.containsSyntheticMedia (YouTube's "altered or synthetic content" label).
Note: uploads from an API project Google hasn't audited stay private until you
change them in YouTube Studio.
"""
import argparse, json, pathlib
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

ap = argparse.ArgumentParser()
ap.add_argument("video_dir"); ap.add_argument("--client-secret", required=True)
ap.add_argument("--privacy", choices=["private", "unlisted", "public"], required=True)
ap.add_argument("--made-for-kids", choices=["yes", "no"], required=True)
a = ap.parse_args()
vd = pathlib.Path(a.video_dir).resolve(); meta = json.loads((vd / "youtube.json").read_text())
import sys; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from levels_2027 import label, check_brackets
meta = label(vd.name, meta); check_brackets(meta)   # SciOly 2027 Div B level label (idempotent)
SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.readonly"]
tok = pathlib.Path(a.client_secret).with_name("youtube_token.json")
creds = Credentials.from_authorized_user_file(str(tok), SCOPES) if tok.exists() else None
if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token: creds.refresh(Request())
    else: creds = InstalledAppFlow.from_client_secrets_file(a.client_secret, SCOPES).run_local_server(port=0)
    tok.write_text(creds.to_json())
yt = build("youtube", "v3", credentials=creds)
ch = yt.channels().list(part="snippet", mine=True).execute()["items"][0]["snippet"]
print("Signed in to channel:", ch["title"], ch.get("customUrl", ""))
body = {"snippet": {k: meta[k] for k in ("title", "description", "tags", "categoryId")},
        "status": {"privacyStatus": a.privacy, "selfDeclaredMadeForKids": a.made_for_kids == "yes",
                   "containsSyntheticMedia": meta["containsSyntheticMedia"]}}
req = yt.videos().insert(part="snippet,status", body=body,
                         media_body=MediaFileUpload(str(vd / "out" / f"{vd.name}.mp4"), chunksize=-1, resumable=True))
resp = None
while resp is None:
    _, resp = req.next_chunk()
print("Uploaded: https://youtube.com/shorts/" + resp["id"], "| status:", resp["status"]["privacyStatus"])
