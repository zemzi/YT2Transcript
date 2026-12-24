
from flask import Flask, request, jsonify
from youtube_transcript_api import YouTubeTranscriptApi
import re

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "success",
        "project": "Zemzi YouTube Transcript",
        "message": "Backend is running"
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route("/transcript", methods=["POST"])
def transcript():
    try:
        data = request.get_json(silent=True) or {}
        video_url = data.get("url", "").strip()

        match = re.search(
            r"(?:v=|youtu\.be/|shorts/|embed/)([a-zA-Z0-9_-]{11})",
            video_url
        )

        if not match:
            return jsonify({
                "success": False,
                "error": "Invalid YouTube URL"
            }), 400

        video_id = match.group(1)

        transcript_list = YouTubeTranscriptApi().fetch(video_id)

        transcript_text = "\n".join(
            item.text for item in transcript_list
        )

        return jsonify({
            "success": True,
            "video_id": video_id,
            "transcript": transcript_text,
            "length": len(transcript_text)
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
