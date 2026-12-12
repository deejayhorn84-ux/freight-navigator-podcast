import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from common import load, BASE
slug = os.environ.get("SLUG", ""); status = os.environ.get("JOB_STATUS", "unknown")
url = os.environ.get("CALLBACK_URL", ""); key = os.environ.get("CALLBACK_KEY", "")
payload = {"slug": slug, "status": status, "dry_run": os.environ.get("DRY_RUN", "false") == "true", "feed_url": BASE + "/feed.xml", "show_url": BASE + "/",
           "run_url": "%s/%s/actions/runs/%s" % (os.environ.get("GITHUB_SERVER_URL", ""), os.environ.get("GITHUB_REPOSITORY", ""), os.environ.get("GITHUB_RUN_ID", ""))}
try:
    ep = load(slug)
    payload.update({k: ep.get(k) for k in ["title", "episode_number", "audio_url", "mp4_url", "duration_secs", "youtube_description", "tags", "published", "summary"]})
    payload["episode_url"] = BASE + "/#" + slug
except Exception as e:
    payload["error"] = "episode json missing: %s" % e
if not url:
    print("no callback url"); sys.exit(0)
req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json", "X-Podcast-Key": key}, method="POST")
try:
    print(urllib.request.urlopen(req, timeout=60).status)
except Exception as e:
    print("callback failed:", e); sys.exit(1)
