from fastapi import FastAPI, HTTPException, Query
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/api/transcript")
def get_transcript(video_id: str):
    """
    Fetch the transcript for a given YouTube video.
    """
    ytt_api = YouTubeTranscriptApi()

    try:
        transcript = ytt_api.fetch(video_id)
        for snippet in transcript:
            print(snippet.text)
        return {"video_id": video_id, "transcript": transcript}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))