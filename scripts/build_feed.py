import html, datetime, os
from email.utils import format_datetime
from common import all_eps, BASE, REPO_DIR
SHOW = "Freight Navigator Podcast"
DESC = ("A weekly briefing for freight brokers, small carriers and dispatchers from Freight Navigator (thefreightnavigator.com): "
        "this week's freight market news with sources, a recap of the Freight Navigator newsletter, and practical desk tips on carrier vetting, "
        "rates and dispatch. Episodes are written and voiced with AI tools from public news sources.")
OWNER_EMAIL = "dkh@mail.grokbot.com"
def esc(s): return html.escape(str(s or ""), quote=True)
def rfc(iso): return format_datetime(datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")))
def hms(s):
    s = int(s or 0); return "%d:%02d:%02d" % (s // 3600, (s % 3600) // 60, s % 60)
eps = all_eps()
items = []
for e in reversed(eps):
    body = e.get("notes_html") or esc(e.get("summary"))
    items.append(f"""    <item>
      <title>{esc(e['title'])}</title>
      <link>{BASE}/#{esc(e['slug'])}</link>
      <guid isPermaLink="false">{esc(e['slug'])}</guid>
      <pubDate>{rfc(e['pub_date'])}</pubDate>
      <description><![CDATA[{body}]]></description>
      <content:encoded><![CDATA[{body}]]></content:encoded>
      <enclosure url="{esc(e['audio_url'])}" length="{int(e.get('size_bytes') or 0)}" type="audio/mpeg"/>
      <itunes:title>{esc(e['title'])}</itunes:title>
      <itunes:summary>{esc(e.get('summary'))}</itunes:summary>
      <itunes:duration>{hms(e.get('duration_secs'))}</itunes:duration>
      <itunes:episode>{int(e.get('episode_number') or 0)}</itunes:episode>
      <itunes:episodeType>full</itunes:episodeType>
      <itunes:explicit>false</itunes:explicit>
      <itunes:image href="{BASE}/cover.jpg"/>
    </item>""")
last = rfc(eps[-1]["pub_date"]) if eps else format_datetime(datetime.datetime.now(datetime.timezone.utc))
feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:podcast="https://podcastindex.org/namespace/1.0">
  <channel>
    <title>{SHOW}</title>
    <link>https://thefreightnavigator.com</link>
    <atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>
    <language>en-us</language>
    <copyright>© {datetime.date.today().year} Freight Navigator</copyright>
    <description>{esc(DESC)}</description>
    <lastBuildDate>{last}</lastBuildDate>
    <image><url>{BASE}/cover.jpg</url><title>{SHOW}</title><link>https://thefreightnavigator.com</link></image>
    <itunes:image href="{BASE}/cover.jpg"/>
    <itunes:author>DJ Horn, Freight Navigator</itunes:author>
    <itunes:summary>{esc(DESC)}</itunes:summary>
    <itunes:owner><itunes:name>DJ Horn</itunes:name><itunes:email>{OWNER_EMAIL}</itunes:email></itunes:owner>
    <itunes:explicit>false</itunes:explicit>
    <itunes:type>episodic</itunes:type>
    <itunes:category text="Business"><itunes:category text="Entrepreneurship"/></itunes:category>
    <itunes:category text="News"><itunes:category text="Business News"/></itunes:category>
    <podcast:locked owner="{OWNER_EMAIL}">no</podcast:locked>
    <podcast:guid>f2dd456a-68e1-5fb6-bfc2-e584769847bc</podcast:guid>
{chr(10).join(items)}
  </channel>
</rss>
"""
open(os.path.join(REPO_DIR, "feed.xml"), "w", encoding="utf-8").write(feed)
cards = "\n".join(f"""<article id="{esc(e['slug'])}"><p class="m">Episode {int(e.get('episode_number') or 0)} · {datetime.datetime.fromisoformat(e['pub_date'].replace('Z','+00:00')).strftime('%B %-d, %Y')} · {int((e.get('duration_secs') or 0)//60)} min</p><h2>{esc(e['title'])}</h2><audio controls preload="none" src="{esc(e['audio_url'])}"></audio>{e.get('notes_html') or ''}</article>""" for e in reversed(eps))
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{SHOW}</title>
<meta name="description" content="{esc(DESC)}"><link rel="alternate" type="application/rss+xml" title="{SHOW}" href="{BASE}/feed.xml">
<style>body{{margin:0;font:16px/1.55 system-ui,sans-serif;background:#040e1d;color:#e8eef6}}main{{max-width:820px;margin:auto;padding:24px}}header{{display:flex;gap:20px;align-items:center}}header img{{width:140px;border-radius:12px}}a{{color:#ff8a1c}}article{{background:#0c203a;border-radius:12px;padding:18px 22px;margin:22px 0}}.m{{color:#aabace;margin:0}}audio{{width:100%}}h1{{margin:.2em 0}}</style></head>
<body><main><header><img src="{BASE}/cover.jpg" alt="Freight Navigator Podcast cover"><div><h1>{SHOW}</h1><p>{esc(DESC)}</p><p><a href="{BASE}/feed.xml">RSS feed</a> · <a href="https://thefreightnavigator.com">thefreightnavigator.com</a></p></div></header>
{cards or '<p>First episode coming soon.</p>'}</main></body></html>"""
open(os.path.join(REPO_DIR, "index.html"), "w", encoding="utf-8").write(page)
print("feed items:", len(eps))
