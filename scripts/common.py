import json, os, glob
BASE = "https://podcast.thefreightnavigator.com"
REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(slug):
    with open(os.path.join(REPO_DIR, "episodes", slug + ".json"), encoding="utf-8") as f:
        return json.load(f)
def save(ep):
    with open(os.path.join(REPO_DIR, "episodes", ep["slug"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(ep, f, indent=2, ensure_ascii=False)
def all_eps(published_only=True):
    eps = []
    for p in glob.glob(os.path.join(REPO_DIR, "episodes", "*.json")):
        with open(p, encoding="utf-8") as f:
            e = json.load(f)
        if not published_only or e.get("published"):
            eps.append(e)
    eps.sort(key=lambda e: e.get("pub_date", ""))
    return eps
