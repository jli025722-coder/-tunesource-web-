import os
import requests
from flask import Flask, jsonify, render_template, request, session, redirect, url_for
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)
app.secret_key = "tunesource-secret-key-2026"
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1)

YANDEX_TOKEN = os.getenv("YANDEX_METRICA_TOKEN")
COUNTER_ID = "114399307"

REGION_RULES = {
    "eastern_europe": ["BY", "RU"],
    "asia": ["CN", "SG"],
    "north_america": ["US", "CA"]
}

TRANSLATIONS = {
    "en": {
        "site_name": "TUNESOURCE",
        "home": "Home",
        "faq": "FAQ",
        "feedback": "Feedback",
        "checklist": "Checklist",
        "blog": "Blog",
        "history": "History",
        "admin": "Admin",
        "hero_title": "CYBER MUSIC HUB",
        "hero_subtitle": "Real-time Music Preview & Track Information Lookup",
        "online": "SYSTEM ONLINE",
        "tracks": "3 TRACKS",
        "ready": "READY",
        "geo_title": "GEO-IP CONTENT PERSONALIZATION",
        "switch_region": "Switch region manually:",
        "country_label": "Country code",
        "region_label": "Region",
        "preview_title": "REAL-TIME MUSIC PREVIEW",
        "download": "Download",
        "search_title": "TRACK INFORMATION LOOKUP",
        "track_name_ph": "Track Name",
        "artist_ph": "Artist",
        "search_btn": "Search",
        "no_result": "No information yet",
        "js_counter": "SELF-WRITTEN JS COUNTER",
        "visits": "Visits",
        "metrica_label": "YANDEX METRICA API",
        "loading": "Loading...",
        "no_data": "No data available",
        "load_failed": "Failed to load data",
        "status": "STATUS",
        "tracks_label": "TRACKS",
        "version": "SYSTEM: v2.0 Cyber",
        "related": "Related Articles",
        "back_home": "Back Home",
        "related_text": "Back to parent article",
        "your_name": "Your name",
        "your_message": "Your message",
        "send": "Send",
        "added_history": "Added to download history",
        "not_found": "No information found",
        "region_content": {
            "eastern_europe": {"title": "Eastern Europe content", "text": "Local preview and news for Belarus and Russia."},
            "asia": {"title": "Asia content", "text": "Regional recommendations for China and Singapore."},
            "north_america": {"title": "North America content", "text": "Special content for the United States and Canada."},
            "default": {"title": "International content", "text": "General TuneSource content for all visitors."}
        }
    },
    "ru": {
        "site_name": "TUNESOURCE",
        "home": "Главная",
        "faq": "FAQ",
        "feedback": "Обратная связь",
        "checklist": "Чек-лист",
        "blog": "Блог",
        "history": "История",
        "admin": "Админ",
        "hero_title": "КИБЕР МУЗЫКАЛЬНЫЙ ХАБ",
        "hero_subtitle": "Предпросмотр музыки в реальном времени и поиск информации о треках",
        "online": "СИСТЕМА ОНЛАЙН",
        "tracks": "3 ТРЕКА",
        "ready": "ГОТОВО",
        "geo_title": "ПЕРСОНАЛИЗАЦИЯ ПО GEO-IP",
        "switch_region": "Ручной выбор региона:",
        "country_label": "Код страны",
        "region_label": "Регион",
        "preview_title": "ПРЕДПРОСМОТР МУЗЫКИ",
        "download": "Скачать",
        "search_title": "ПОИСК ИНФОРМАЦИИ О ТРЕКЕ",
        "track_name_ph": "Название трека",
        "artist_ph": "Исполнитель",
        "search_btn": "Найти",
        "no_result": "Информации пока нет",
        "js_counter": "СЧЕТЧИК НА JS",
        "visits": "Посещения",
        "metrica_label": "API ЯНДЕКС МЕТРИКА",
        "loading": "Загрузка...",
        "no_data": "Нет данных",
        "load_failed": "Не удалось загрузить данные",
        "status": "СТАТУС",
        "tracks_label": "ТРЕКИ",
        "version": "СИСТЕМА: v2.0 Cyber",
        "related": "Связанные статьи",
        "back_home": "На главную",
        "related_text": "Вернуться к родительской статье",
        "your_name": "Ваше имя",
        "your_message": "Ваше сообщение",
        "send": "Отправить",
        "added_history": "Добавлено в историю загрузок",
        "not_found": "Информация не найдена",
        "region_content": {
            "eastern_europe": {"title": "Контент для Восточной Европы", "text": "Локальные превью и новости для Беларуси и России."},
            "asia": {"title": "Контент для Азии", "text": "Региональные рекомендации для Китая и Сингапура."},
            "north_america": {"title": "Контент для Северной Америки", "text": "Специальный контент для США и Канады."},
            "default": {"title": "Международный контент", "text": "Общий контент TuneSource для всех посетителей."}
        }
    },
    "zh": {
        "site_name": "TUNESOURCE",
        "home": "首页",
        "faq": "常见问题",
        "feedback": "反馈",
        "checklist": "清单",
        "blog": "博客",
        "history": "历史记录",
        "admin": "管理",
        "hero_title": "赛博音乐中心",
        "hero_subtitle": "实时音乐预览与曲目信息查询",
        "online": "系统在线",
        "tracks": "3 首曲目",
        "ready": "就绪",
        "geo_title": "IP 地区内容个性化",
        "switch_region": "手动切换地区：",
        "country_label": "国家代码",
        "region_label": "地区",
        "preview_title": "实时音乐预览",
        "download": "下载",
        "search_title": "曲目信息查询",
        "track_name_ph": "曲目名称",
        "artist_ph": "歌手",
        "search_btn": "搜索",
        "no_result": "暂无信息",
        "js_counter": "JS 本地计数器",
        "visits": "访问量",
        "metrica_label": "Yandex 统计 API",
        "loading": "加载中...",
        "no_data": "暂无数据",
        "load_failed": "数据加载失败",
        "status": "状态",
        "tracks_label": "曲目",
        "version": "系统：v2.0 Cyber",
        "related": "相关文章",
        "back_home": "返回首页",
        "related_text": "返回上级文章",
        "your_name": "你的名字",
        "your_message": "你的留言",
        "send": "发送",
        "added_history": "已加入下载历史",
        "not_found": "未找到信息",
        "region_content": {
            "eastern_europe": {"title": "东欧内容", "text": "面向白俄罗斯与俄罗斯的本地预览和资讯。"},
            "asia": {"title": "亚洲内容", "text": "面向中国、新加坡的地区推荐。"},
            "north_america": {"title": "北美内容", "text": "面向美国、加拿大的专属内容。"},
            "default": {"title": "国际内容", "text": "面向所有访客的 TuneSource 通用内容。"}
        }
    }
}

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
        "content": "Many people want to enjoy high-quality music without expensive subscriptions. However, not every free music website is safe. Some websites share copyrighted songs without permission and may contain harmful advertisements. TuneSource is an educational demo. Visitors can listen to previews in the browser without creating an account or installing software. Respect copyright and do not redistribute music without permission."
    },
    {
        "slug": "cyber-music",
        "title": "What Is Cyber Music",
        "content": "Cyber music is an electronic genre inspired by science fiction and cyberpunk culture. It often uses synthesizers, drum machines, atmospheric effects and reverb. The sound can evoke neon cities, virtual reality and futuristic streets. Producers may combine nostalgic electronic sounds with modern digital production tools."
    },
    {
        "slug": "music-preview",
        "title": "Why Real-time Music Preview Matters",
        "content": "Music preview lets visitors evaluate rhythm, melody and vocal style before collecting a track. Without preview, users may save songs they do not like. An in-browser player improves the user experience because visitors can pause, adjust volume and switch tracks quickly. Longer visits and better interaction can also give search engines positive signals about the website."
    }
]

blog_subpages = [
    {
        "parent_slug": "free-music",
        "slug": "copyright-basics",
        "title": "Copyright Basics for Free Music Listeners",
        "content": "Listening to free music does not mean owning it. Copyright protects the work of artists. Free preview, free download and permission to redistribute are three different things."
    },
    {
        "parent_slug": "free-music",
        "slug": "safe-platforms",
        "title": "How to Choose Safe Free-music Platforms",
        "content": "A trustworthy platform clearly explains copyright rules and what visitors may do with the audio. Avoid pages with aggressive pop-ups, unknown downloads and stolen music."
    },
    {
        "parent_slug": "cyber-music",
        "slug": "instruments",
        "title": "Digital Instruments Used in Cyber-music Production",
        "content": "Cyber-music producers often use virtual synthesizers and digital audio workstations. Synthesizers can create bright leads, deep basses and atmospheric pads that are difficult to produce with acoustic instruments."
    }
]


def get_lang():
    return session.get("lang", "en")


def get_client_ip():
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.remote_addr or ""


def get_country_code(ip):
    manual_cc = session.get("manual_country")
    if manual_cc and len(manual_cc) == 2:
        return manual_cc

    test_country = request.args.get("test_country", "").upper()
    if test_country and len(test_country) == 2:
        return test_country

    if not ip or ip.startswith(("127.", "10.", "192.168.", "172.")):
        return "BY"

    try:
        resp = requests.get(
            f"http://ip-api.com/json/{ip}",
            params={"fields": "status,countryCode"},
            timeout=3
        )
        data = resp.json()
        if data.get("status") == "success":
            return data.get("countryCode", "")
    except Exception:
        pass
    return ""


def get_region(country_code):
    for region, countries in REGION_RULES.items():
        if country_code in countries:
            return region
    return "default"


@app.route("/lang/<lang>")
def set_language(lang):
    if lang in TRANSLATIONS:
        session["lang"] = lang
    return redirect(request.referrer or url_for("index"))


@app.context_processor
def inject_globals():
    lang = get_lang()
    t = TRANSLATIONS[lang]
    ip = get_client_ip()
    country_code = get_country_code(ip)
    region = get_region(country_code)
    return {
        "lang": lang,
        "t": t,
        "visitor_ip": ip,
        "country_code": country_code or "Unknown",
        "region": region,
        "regional_content": t["region_content"][region]
    }


@app.route("/setregion/<cc>")
def setregion(cc):
    cc = cc.upper()
    session["manual_country"] = cc
    return redirect(request.referrer or "/")


@app.route("/")
def index():
    return render_template("index.html", music=music_list)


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


@app.route("/blog/<slug>")
def blog_detail(slug):
    post = next((p for p in blog_posts if p["slug"] == slug), None)
    subs = [s for s in blog_subpages if s["parent_slug"] == slug]
    return render_template("blog_detail.html", post=post, posts=blog_posts, subpages=subs)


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
    return jsonify({"title": title, "artist": artist, "genre": "Cyber / Electronic"})


@app.route("/api/geo")
def geo_api():
    ip = get_client_ip()
    cc = get_country_code(ip)
    reg = get_region(cc)
    return jsonify({
        "ip": ip,
        "country_code": cc,
        "region": reg,
        "content": TRANSLATIONS[get_lang()]["region_content"][reg]
    })


@app.route("/api/metrica_visits")
def metrica_visits():
    if not YANDEX_TOKEN:
        return jsonify({"error": "Token not set"}), 500
    url = "https://api-metrika.yandex.net/stat/v1/data"
    params = {"ids": COUNTER_ID, "metrics": "ym:s:visits", "date1": "2026-01-01", "date2": "today"}
    headers = {"Authorization": f"OAuth {YANDEX_TOKEN}"}
    try:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/robots.txt")
def robots():
    txt = """User-agent: *
Allow: /
Disallow: /admin

Sitemap: https://tunesource-web.onrender.com/sitemap.xml
"""
    return txt, 200, {"Content-Type": "text/plain"}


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
    return xml, 200, {"Content-Type": "application/xml"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
