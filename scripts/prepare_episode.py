# Write episodes/<slug>.json from the record n8n sends in the dispatch payload (n8n is the control point).
import os, sys, json, datetime
from common import REPO_DIR
slug = os.environ["SLUG"]
raw = os.environ.get("EPISODE_JSON", "null")
path = os.path.join(REPO_DIR, "episodes", slug + ".json")
ep = json.loads(raw) if raw and raw.strip() != "null" else None
if ep is None:
    if os.path.exists(path):
        print("using existing record"); sys.exit(0)
    sys.exit("no episode record in the dispatch and none in the repo")
if ep.get("slug") != slug or not ep.get("title") or not ep.get("pub_date"):
    sys.exit("episode record needs slug (matching), title and pub_date")
keep = ["slug", "title", "summary", "notes_md", "notes_html", "youtube_description", "tags", "pub_date", "words"]
rec = {k: ep.get(k) for k in keep}
rec["tags"] = [str(t) for t in (rec.get("tags") or [])][:20]
rec["created_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
rec["published"] = False
os.makedirs(os.path.dirname(path), exist_ok=True)
json.dump(rec, open(path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("record written", slug)
