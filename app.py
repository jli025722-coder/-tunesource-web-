import os
import datetime
import requests
from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

COUNTER_ID = "114399307"
TOKEN = os.getenv("YANDEX_METRICA_TOKEN")
API_URL = "https://api-metrika.yandex.net/stat/v1/data"

music_list = [
    {"id": 1, "title": "Sunny Day", "artist": "Alice", "cover": "cover1.jpg", "preview": "/static/preview1.mp3"},
    {"id": 2, "title": "Midnight Wind", "artist": "Bob", "cover": "cover2.jpg", "preview": "/static/preview2.mp3"},
    {"id": 3, "title": "Ocean Wave", "artist": "Cindy", "cover": "cover3.jpg", "preview": "/static/preview3.mp3"}
]
download_records = []


@app.route('/api/track_info')
def track_info():
    title = request.args.get('title', '')
    artist = request.args.get('artist', '')
    if not title:
        return jsonify({"msg": "Please enter track name"})
    url = f"https://musicbrainz.org/ws/2/recording?query={title}%20{artist}&fmt=json"
    headers = {"User-Agent": "TuneSource/1.0"}
    try:
        res = requests.get(url, headers=headers, timeout=5)
        return jsonify(res.json())
    except Exception:
        return jsonify({"error": "API connection timeout"}), 200


@app.route('/api/download', methods=["POST"])
def add_download():
    data = request.get_json()
    record = {
        "title": data["title"],
        "artist": data["artist"],
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    download_records.append(record)
    return jsonify({"ok": True})


@app.route('/api/metrica_visits')
def get_visits():
    if not TOKEN:
        return jsonify({"visits": 0, "note": "Token not set"}), 200
    headers = {"Authorization": f"OAuth {TOKEN}"}
    params = {
        "ids": COUNTER_ID,
        "metrics": "ym:s:visits",
        "date1": "30daysAgo",
        "date2": "today"
    }
    try:
        resp = requests.get(API_URL, headers=headers, params=params, timeout=5)
        return jsonify(resp.json())
    except Exception:
        return jsonify({"visits": 0, "note": "Yandex API timeout"}), 200


@app.route('/')
def index():
    return render_template("index.html", music=music_list)


@app.route('/history')
def history_page():
    return render_template("history.html", records=download_records)


@app.route('/admin')
def admin_page():
    return render_template("admin.html", music=music_list)


@app.route('/robots.txt')
def robots():
    return """User-agent: Googlebot
Allow: /
Disallow: /admin

User-agent: Baiduspider
Allow: /
Disallow: /admin

User-agent: YandexBot
Allow: /
Disallow: /admin

User-agent: Bingbot
Allow: /
Disallow: /admin

User-agent: *
Allow: /
Disallow: /admin

Sitemap: https://tunesource-web.onrender.com/sitemap.xml
""", 200, {"Content-Type": "text/plain"}


@app.route('/sitemap.xml')
def sitemap():
    return '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://tunesource-web.onrender.com/</loc></url>
<url><loc>https://tunesource-web.onrender.com/history</loc></url>
<url><loc>https://tunesource-web.onrender.com/admin</loc></url>
</urlset>''', 200, {"Content-Type": "application/xml"}


if __name__ == '__main__':
    app.run(debug=False)
