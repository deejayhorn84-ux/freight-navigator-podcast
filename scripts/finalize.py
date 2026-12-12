import sys, os, subprocess, json
from common import load, save, all_eps, BASE
slug, mp3, mp4 = sys.argv[1], sys.argv[2], sys.argv[3]
ep = load(slug)
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3]).decode().strip())
ep["duration_secs"] = int(round(dur))
ep["size_bytes"] = os.path.getsize(mp3)
ep["audio_url"] = BASE + "/audio/" + slug + ".mp3"
ep["mp4_url"] = "https://github.com/%s/releases/download/%s/%s.mp4" % (os.environ["GITHUB_REPOSITORY"], slug, slug)
if not ep.get("episode_number"):
    nums = [e.get("episode_number") or 0 for e in all_eps() if e["slug"] != slug]
    ep["episode_number"] = (max(nums) if nums else 0) + 1
ep["published"] = True
save(ep)
print(json.dumps({k: ep[k] for k in ["slug", "episode_number", "duration_secs", "size_bytes"]}))
