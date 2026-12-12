import sys, os, datetime
from PIL import Image, ImageDraw, ImageFont
from common import load, REPO_DIR
slug, out = sys.argv[1], sys.argv[2]
ep = load(slug)
A = os.path.join(REPO_DIR, "assets")
img = Image.open(os.path.join(A, "video-base.png")).convert("RGB")
d = ImageDraw.Draw(img)
BOLD = os.path.join(A, "DejaVuSans-Bold.ttf"); REG = os.path.join(A, "DejaVuSans.ttf")
def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines
x, maxw = 920, 900
date = datetime.datetime.fromisoformat(ep["pub_date"].replace("Z", "+00:00")).strftime("%B %-d, %Y")
num = ep.get("episode_number")
d.text((x, 200), ("EPISODE %s  |  " % num if num else "") + date.upper(), font=ImageFont.truetype(BOLD, 34), fill=(255, 138, 28))
size = 84
while size > 44:
    f = ImageFont.truetype(BOLD, size); lines = wrap(ep["title"], f, maxw)
    if len(lines) <= 4: break
    size -= 6
y = 290
for ln in lines:
    d.text((x, y), ln, font=f, fill=(255, 255, 255)); y += int(size * 1.22)
d.text((x, 880), "Weekly freight market news, newsletter recap and desk tips", font=ImageFont.truetype(REG, 30), fill=(170, 186, 206))
d.text((x, 930), "thefreightnavigator.com", font=ImageFont.truetype(BOLD, 34), fill=(255, 255, 255))
img.save(out)
