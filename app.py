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

# L3 三级文章
blog_posts = [
    {
        "slug": "free-music",
        "title": "How to Find Free Online Music",
        "content": "Nowadays, countless internet users want to enjoy high‑quality music without paying expensive monthly subscription fees for big streaming platforms. However, searching for free music online can be very tricky for beginners. A large number of unknown websites offer so‑called free music, but many of them share copyrighted songs without getting permission from original artists. Using these unsafe websites may cause copyright risks for visitors, and some pages even carry harmful advertisements or dangerous malware. On TuneSource, every piece of sample music is prepared for educational website demonstration. Users can listen to music previews safely inside the web browser. You will never be asked to register an account, fill in personal information, or install extra software on your computer or mobile phone. The whole process is simple and lightweight. When you open the homepage, you just scroll down and look through colourful track cards. Press the play button and you can start listening immediately. Once you find a piece of music you really enjoy, you can click the download button. The website will store your listening record in the download history page. Later you can go back and check all your favourite tracks again. It is very important for every internet user to understand basic copyright knowledge. Even when you find free‑preview music resources online, you still need to respect the hard work of music creators. You should not copy, redistribute or sell artist works without official permission. This article belongs to our music‑related content silo. It connects to our main blog page and other related articles about cyber‑music and real‑time track preview."
    },
    {
        "slug": "cyber-music",
        "title": "What Is Cyber Music",
        "content": "Cyber music is a modern electronic music genre deeply influenced by science‑fiction stories, cyberpunk culture and futuristic digital imagination. This special musical style first became popular along with the fast development of personal computers and digital audio production tools. Unlike traditional acoustic music that mainly uses guitars, drums and pianos, cyber‑music heavily depends on synthesizers, drum machines and digital sound effects. Producers often create bright shining synth melodies, strong pulsing electronic beats, deep atmospheric background sound and digital reverb effects. When you listen to cyber‑music, you can easily imagine neon‑lighted futuristic cities, virtual reality worlds, high‑tech streets at night and digital‑space scenes. Many music creators mix old‑school 1980s electronic sounds with brand‑new modern digital techniques. They combine nostalgic retro audio texture and fresh futuristic feeling together. On TuneSource, all three sample music tracks are designed under this cyber‑music aesthetic theme. When visitors play these preview tracks, they can directly feel the sound feature of this genre. Learning basic knowledge about cyber‑music helps ordinary listeners improve their music appreciation skill. People can tell the difference between electronic sub‑genres and understand how digital tools change modern music creation. This article is one long‑tail grandchild page inside our content silo. It links back to the parent blog page, homepage and other related blog articles on our TuneSource website."
    },
    {
        "slug": "music-preview",
        "title": "Why Real‑time Music Preview Matters",
        "content": "Real‑time music preview is one of the most valuable core functions for modern music‑related websites. Before users decide to collect or save a music track, they want to get a short sample and judge whether they actually like this piece of work. Without a built‑in preview feature, website visitors may waste plenty of time. They might store many music files, only to finally find out that the rhythm, melody or vocal style does not fit their personal taste at all. The real‑time preview player built on TuneSource runs fully inside your web browser. You do not need to open new tabs or launch extra desktop software. You can adjust audio volume freely, pause playback anytime, and quickly switch between different music cards. All these small improvements greatly lift overall user experience for our site. Good user experience brings many benefits for both visitors and website owners. When users can quickly test music samples, they will stay longer on our web pages and browse more content. From the SEO perspective, longer average visiting time sends positive signals to search engines. Search bots will easily recognise that our website forms a complete music‑focused content silo. They will understand our site topic and rank our pages better for music‑related search keywords. Real‑time preview is not only convenient for listeners; it also respects music creators. Users will not download large‑size audio files blindly. This article connects to our main blog parent page, site homepage and the other two grandchild blog articles in our topic cluster."
    }
]

# L4 第四级页面（更深一层，子‑子页面）
blog_subpages = [
    {
        "parent_slug":"free-music",
        "slug":"copyright-basics",
        "title":"Copyright Basics for Free Music Listeners",
        "content":"Copyright protects music creators from unauthorised copying and sharing. Even if music can be listened for free online, it does not mean you own that track. Many beginners misunderstand free preview as free download‑and‑redistribute permission. If you share artist’s work on your social media without agreement, you may face copyright warnings. On educational demo websites such as TuneSource, tracks are only for preview purpose for class assignment. Users cannot reuse those audio files for their own commercial projects. Understanding copyright helps you stay safe while enjoying online music resources."
    },
    {
        "parent_slug":"free-music",
        "slug":"safe-platforms",
        "title":"How to Choose Safe Free‑music Platforms",
        "content":"Not every website claiming “free music” is trustworthy. Bad platforms contain pop‑up ads, malware links and stolen music resources. You should look for clear copyright statements on the footer of each music website. Trustworthy platforms tell visitors exactly what you can and cannot do with the audio files. TuneSource shows it is an educational demo site, so users know the limits of the sample tracks. Learning to identify safe platforms improves your whole internet‑using experience."
    },
    {
        "parent_slug":"cyber-music",
        "slug":"instruments",
        "title":"Digital Instruments Used In Cyber‑music Production",
        "content":"Cyber‑music producers rarely use traditional real‑world acoustic instruments. Instead, they use virtual synthesizer plugins inside digital audio workstations. Synthesizers can generate brand‑new artificial tones which you cannot get from real pianos or guitars. Different synth settings create bright neon‑style leads, deep bass and soft atmospheric pads. Learning these virtual instruments lets you understand how futuristic‑sounding cyber‑music is actually made."
    }
]


@app.route("/")
def index():
    return render_template("index.html", music=music_list)

# L2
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

# L3
@app.route("/blog/<slug>")
def blog_detail(slug):
    post = next((p for p in blog_posts if p["slug"] == slug), None)
    subs = [s for s in blog_subpages if s["parent_slug"] == slug]
    return render_template("blog_detail.html", post=post, posts=blog_posts, subpages=subs)

# L4 第四级（更深一级） /blog/父文章/子小节
@app.route("/blog/<parent_slug>/<sub_slug>")
def blog_sub_detail(parent_slug, sub_slug):
    parent_post = next((p for p in blog_posts if p["slug"] == parent_slug), None)
    subpage = next((s for s in blog_subpages if s["slug"] == sub_slug and s["parent_slug"] == parent_slug), None)
    return render_template("blog_sub_detail.html", parent_post=parent_post, subpage=subpage)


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
    return content, 200, {"Content-Type":"text/plain"}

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
<url><loc>https://tunesource-web.onrender.com/blog/free-music/copyright-basics</loc></url>
<url><loc>https://tunesource-web.onrender.com/blog/free-music/safe-platforms</loc></url>
<url><loc>https://tunesource-web.onrender.com/blog/cyber-music/instruments</loc></url>
</urlset>
"""
    return xml, 200, {"Content-Type":"application/xml"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
