import os
import requests
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

YANDEX_TOKEN = os.getenv("YANDEX_METRICA_TOKEN")
COUNTER_ID = "114399307"

music_list = [
    {"id": 1, "title": "Sunny Day", "artist": "Alice", "preview": "static/track1.mp3"},
    {"id": 2, "title": "Midnight Wind", "artist": "Bob", "preview": "static/track2.mp3"},
    {"id": 3, "title": "Ocean Wave", "artist": "Cindy", "preview": "static/track3.mp3"}
]

download_records = []

faq_data = [
    {"q": "Is TuneSource free?", "a": "Yes, you can preview tracks online for free."},
    {"q": "Can I download music?", "a": "You can save the record in the download history."},
    {"q": "What is cyber music?", "a": "It is electronic style music with futuristic atmosphere."}
]

blog_posts = [
    {
        "slug": "free-music",
        "title": "How to Find Free Online Music",
        "content": "Many people are looking for high‑quality music they can preview without paying expensive subscription fees. Not all free music online is safe; some websites host copyrighted tracks without permission. On TuneSource, users can preview music legally in the browser. You do not need to create an account or install extra software. Simply open the website, browse the track cards, and press the play button. When you find a song you enjoy, you can save your download record to review later in the history page. Always make sure you respect artist copyright when you use free‑to‑preview music resources."
    },
    {
        "slug": "cyber-music",
        "title": "What Is Cyber Music",
        "content": "Cyber music is a modern electronic music style inspired by science‑fiction and futuristic digital worlds. It often uses bright synthesizer sounds, pulsing beats, atmospheric background effects and reverb. This genre connects to cyberpunk visual culture: neon lights, digital cities and virtual reality environments. Many cyber‑music creators combine old‑school electronic sounds with new digital production tools. On TuneSource, our sample tracks follow this cyber‑music aesthetic. Understanding this genre helps listeners recognise electronic sound features and appreciate digital music creation."
    },
    {
        "slug": "music-preview",
        "title": "Why Real‑time Music Preview Matters",
        "content": "Real‑time music preview lets users listen to part of a track before they decide to save or collect it. Without preview function, users may waste time saving music they actually dislike. The preview player on TuneSource works directly inside the web page. You can adjust volume, pause playback and switch between different tracks quickly. This feature improves user experience: visitors can evaluate rhythm, melody and vocal style in seconds. For web‑site SEO, good user experience also keeps visitors staying longer on your content silo pages, which helps search‑engines understand your music‑related topic."
    }
]


@app.route("/")
def index():
    return render_template("index.html", music=music_list)


# ----- Level 2 二级页面 -----
@app.route("/blog")
def blog():
    return render_template("blog.html", posts=blog_posts)


@app.route("/faq")
def faq():
    return render_template("faq.html", faqs=faq_data)


@app.route("/feedback")
def feedback():
    return render_template("feedback.html")


@app.route("/checklist")
def checklist():
    return render_template("checklist.html")


# ----- Level3 三级文章页面 -----
@app.route("/blog/<slug>")
def blog_detail(slug):
    post = next((p for p in blog_posts if p["slug"] == slug), None)
    return render_template("blog_detail.html", post=post, posts=blog_posts)


@app.route("/history")
def history_page():
    return render_template("history.html", records=download_records)


@app.route("/admin")
def admin_page():
    return render_template("admin.html", music=music_list)


@app.route("/api/download", methods=["POST"])
def api_download():
    data = request.json
    download_records.append(data)
    return jsonify({"status": "ok"})


@app.route("/api/track_info")
def track_info():
    title = request.args.get("title", "")
    artist = request.args.get("artist", "")
    return jsonify({
        "title": title,
        "artist": artist,
        "genre": "Cyber / Electronic"
    })


@app.route("/api/metrica_visits")
def metrica_visits():
    if not YANDEX_TOKEN:
        return jsonify({"error": "Token not set"}), 500
    url = "https://api-metrika.yandex.net/stat/v1/data"
    params = {
        "ids": COUNTER_ID,
        "metrics": "ym:s:visits",
        "date1": "2026-01-01",
        "date2": "today"
    }
    headers = {"Authorization": f"OAuth {YANDEX_TOKEN}"}
    try:
        resp = requests.get(url, params=params, headers=headers, timeout=10)
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/robots.txt")
def robots():
    content = """User-agent: *
Allow: /
Disallow: /admin

Sitemap: https://tunesource-web.onrender.com/sitemap.xml
"""
    return content, 200, {"Content-Type": "text/plain"}


@app.route("/sitemap.xml")
def sitemap():
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://tunesource-web.onrender.com/</loc></url>
<url><loc>https://tunesource-web.onrender.com/blog</loc></url>
<url><loc>https://tunesource-web.onrender.com/faq</loc></url>
<url><loc>https://tunesource-web.onrender.com/blog/free-music</loc></url>
<url><loc>https://tunesource-web.onrender.com/blog/cyber-music</loc></url>
<url><loc>https://tunesource-web.onrender.com/blog/music-preview</loc></url>
</urlset>
"""
    return xml, 200, {"Content-Type": "application/xml"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
