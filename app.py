from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# ---------------------- 原有你的音乐数据 ----------------------
music_list = [
    {"id":1, "title":"Sunny Day", "artist":"Alice", "cover":"cover1.jpg", "url":"track1.mp3"},
    {"id":2, "title":"Midnight Wind", "artist":"Bob", "cover":"cover2.jpg", "url":"track2.mp3"},
    {"id":3, "title":"Ocean Wave", "artist":"Cindy", "cover":"cover3.jpg", "url":"track3.mp3"}
]
download_records = []

# ---------------------- 新增：FAQ 数据 ----------------------
faq_data = [
    {"q":"How to preview music?", "a":"Click the play button on the track card to listen to preview."},
    {"q":"Is download free?", "a":"Yes, all tracks on TuneSource are free for preview and download in this demo."},
    {"q":"Where can I find my download history?", "a":"Visit the history page from the navigation menu."}
]

# ---------------------- 新增：Checklist 数据 ----------------------
checklist_items = [
    {"text":"Find desired track", "done":False},
    {"text":"Preview before download", "done":False},
    {"text":"Check download history", "done":False},
    {"text":"Send feedback if you find bugs", "done":False}
]

# ---------------------- 新增：Blog 文章 ----------------------
blog_posts = [
    {"title":"Welcome to TuneSource", "date":"2026-12-03", "content":"TuneSource is a simple music library for preview and download tracks."},
    {"title":"New music feature update", "date":"2026-12-03", "content":"We added FAQ, feedback, checklist and blog pages for this assignment."}
]

# ---------------------- 原有路由 ----------------------
@app.route('/')
def index():
    return render_template("index.html", music=music_list)

@app.route('/history')
def history_page():
    return render_template("history.html", records=download_records)

@app.route('/admin')
def admin_page():
    return render_template("admin.html", music=music_list)

# ---------------------- 新页面路由 ----------------------
@app.route('/faq')
def faq():
    return render_template("faq.html", faq=faq_data)

@app.route('/feedback', methods=["GET","POST"])
def feedback():
    if request.method == "POST":
        name = request.form.get("name")
        message = request.form.get("message")
        print(f"Feedback received: {name}, {message}")
    return render_template("feedback.html")

@app.route('/checklist')
def checklist():
    return render_template("checklist.html", items=checklist_items)

@app.route('/blog')
def blog():
    return render_template("blog.html", posts=blog_posts)

# robots + sitemap 保留
@app.route("/robots.txt")
def robots():
    return """User-agent: *
Allow: /
Disallow: /admin
Sitemap: https://tunesource-web.onrender.com/sitemap.xml
""", 200, {"Content-Type":"text/plain"}

@app.route("/sitemap.xml")
def sitemap():
    return '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://tunesource-web.onrender.com/</loc></url>
<url><loc>https://tunesource-web.onrender.com/faq</loc></url>
<url><loc>https://tunesource-web.onrender.com/feedback</loc></url>
<url><loc>https://tunesource-web.onrender.com/checklist</loc></url>
<url><loc>https://tunesource-web.onrender.com/blog</loc></url>
</urlset>''', 200, {"Content-Type":"application/xml"}

if __name__ == "__main__":
    app.run(debug=True)
