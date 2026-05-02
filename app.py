from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

BING_API_KEY = os.environ.get("BING_API_KEY", "")
BING_ENDPOINT = "https://api.cognitive.microsoft.com/bing/v7.0/videos/search"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    sort_by = request.args.get("sortBy", "")
    duration = request.args.get("videoLength", "")
    freshness = request.args.get("freshness", "")
    resolution = request.args.get("videoResolution", "")
    safe = request.args.get("safeSearch", "Moderate")

    if not query:
        return jsonify({"error": "No query provided"}), 400

    api_key = BING_API_KEY
    if not api_key:
        return jsonify({"error": "BING_API_KEY environment variable not set on server."}), 500

    params = {
        "q": query,
        "count": 20,
        "mkt": "en-US",
        "safeSearch": safe,
    }
    if sort_by:
        params["sortBy"] = sort_by
    if duration:
        params["videoLength"] = duration
    if freshness:
        params["freshness"] = freshness
    if resolution:
        params["videoResolution"] = resolution

    headers = {"Ocp-Apim-Subscription-Key": api_key}

    try:
        resp = requests.get(BING_ENDPOINT, params=params, headers=headers, timeout=10)
        resp.raise_for_status()
        return jsonify(resp.json())
    except requests.exceptions.HTTPError as e:
        return jsonify({"error": str(e)}), resp.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
