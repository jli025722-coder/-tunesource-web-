from flask import Flask, render_template, Response
import datetime

app = Flask(__name__)

# 你的数据
music_list = [
    {"id": 1, "title": "Sunny Day", "artist": "Alice", "cover": "cover1.jpg", "url": "#"},
    {"id": 2, "title": "Midnight Wind", "artist": "Bob", "cover": "cover2.jpg", "url": "#"},
    {"id": 3, "title": "Ocean Wave", "artist": "Cindy", "cover": "cover3.jpg", "url": "#"}
]
download_records = []

# 改成你的 Render 域名
SITE_URL = "https://tunesource-web.onrender.com"

@app.route('/')
def index():
    return render_template("index.html", music=music_list)

@app.route('/history')
def history_page():
    return render_template("history.html", records=download_records)

@app.route('/admin')
def admin_page():
    return render_template("admin.html", music=music_list)

# robots.txt
@app.route('/robots.txt')
def robots():
    content = f"""User-agent: *
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
"""
    return Response(content, mimetype="text/plain")

# sitemap.xml
@app.route('/sitemap.xml')
def sitemap():
    today = datetime.date.today().isoformat()
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{SITE_URL}/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>{SITE_URL}/history</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>{SITE_URL}/admin</loc>
    <lastmod>{today}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.5</priority>
  </url>
</urlset>
"""
    return Response(xml, mimetype="application/xml")

# Google 验证文件
@app.route('/google9177fc790f1f2176.html')
def google_verify():
    return render_template("google9177fc790f1f2176.html")

if __name__ == '__main__':
    app.run(debug=True)
