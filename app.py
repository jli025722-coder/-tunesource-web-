# app.py
from flask import Flask, jsonify, request, render_template
import datetime
import requests

app = Flask(__name__)

music_list = [
    {"id":1, "title":"Sunny Day", "artist":"Alice", "cover":"cover1.jpg", "url":"#", "preview":"/static/preview1.mp3"},
    {"id":2, "title":"Midnight Wind", "artist":"Bob", "cover":"cover2.jpg", "url":"#", "preview":"/static/preview2.mp3"},
    {"id":3, "title":"Ocean Wave", "artist":"Cindy", "cover":"cover3.jpg", "url":"#", "preview":"/static/preview3.mp3"}
]
download_records = []

@app.route('/')
def index():
    return render_template("index.html", music=music_list)

@app.route('/history')
def history_page():
    return render_template("history.html", records=download_records)

@app.route('/admin')
def admin_page():
    return render_template("admin.html", music=music_list)

@app.route('/api/track_info')
def track_info():
    title = request.args.get('title','')
    artist = request.args.get('artist','')
    if not title:
        return jsonify({"msg":"Please enter track name"})
    url = f"https://musicbrainz.org/ws/2/recording?query={title}%20{artist}&fmt=json"
    headers = {"User-Agent": "TuneSource/1.0"}
    res = requests.get(url, headers=headers)
    return jsonify(res.json())

@app.route('/api/download', methods=["POST"])
def add_download():
    data = request.get_json()
    record = {
        "title": data["title"],
        "artist": data["artist"],
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    download_records.append(record)
    return jsonify({"ok":True})

@app.route('/robots.txt')
def robots():
    return """User-agent: *
Allow: /
Sitemap: https://your-render-domain/sitemap.xml
""", 200, {"Content-Type":"text/plain"}

@app.route('/sitemap.xml')
def sitemap():
    return '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://your-render-domain/</loc></url>
<url><loc>https://your-render-domain/history</loc></url>
<url><loc>https://your-render-domain/admin</loc></url>
</urlset>''',200,{"Content-Type":"application/xml"}

if __name__ == '__main__':
    app.run(debug=True)
