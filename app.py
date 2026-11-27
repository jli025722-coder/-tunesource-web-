from flask import Flask, jsonify, request, render_template, Response
import datetime

app = Flask(__name__)

music_list = [
    {"id":1, "title":"Sunny Day", "artist":"Alice", "cover":"cover1.jpg", "url":"#"},
    {"id":2, "title":"Midnight Wind", "artist":"Bob", "cover":"cover2.jpg", "url":"#"},
    {"id":3, "title":"Ocean Wave", "artist":"Cindy", "cover":"cover3.jpg", "url":"#"}
]
download_records = []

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

@app.route('/api/search')
def api_search():
    q = request.args.get("q","").lower()
    res = [m for m in music_list if q in m["title"].lower() or q in m["artist"].lower()]
    return jsonify(res)

@app.route('/api/download', methods=["POST"])
def api_download():
    data = request.get_json()
    mid = data.get("id")
    m = next((x for x in music_list if x["id"] == mid), None)
    if m:
        download_records.append({
            "title":m["title"],
            "artist":m["artist"],
            "time":datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        return jsonify({"ok":True})
    return jsonify({"ok":False})

# robots.txt
@app.route('/robots.txt')
def robots_txt():
    txt = f"""User-agent: *
Allow: /
Sitemap: {SITE_URL}/sitemap.xml
"""
    return Response(txt, mimetype="text/plain")

# sitemap.xml
@app.route('/sitemap.xml')
def sitemap_xml():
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

if __name__ == '__main__':
    app.run(debug=True)
