"""UGC prototype finisher: hook text + Hindi captions + AI label + WhatsApp watermark + disclaimer + DM Now end card.
Input clip URL is read from ugc_proto/in_url.txt. Output: videos/ugc_beauti_skeptic_v2.mp4. Run via: python make_reel.py ugc_overlay"""
import os, re, subprocess, urllib.request
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
WATERMARK = "WhatsApp 7596985205"
LATIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
DEVA = next((p for p in ["/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf",
                         "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"] if os.path.exists(p)), LATIN)
OUT = "videos/ugc_beauti_skeptic_v2.mp4"
HOOK1, HOOK2 = "हर्बल = सिर्फ़ बातें?", "सुबह | शाम 5 बजे | रात"
CAP1 = "मुझे लगता था ये हर्बल चीज़ें बस बातें हैं।"
CAP2 = "ये तीन बॉटल का 90 दिन का रूटीन है, कमेंट में CHART लिखो।"
DISC = "Wellness product, dawai nahi. Results alag-alag ho sakte hain. Doctor ki salah lein."
END_SECS = 2.6

def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print("FFMPEG FAIL:", " ".join(c)[:400], r.stderr[-1500:]); raise SystemExit(1)

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip())

def has_audio(p):
    return bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())

def draw_mixed(d, cx, y, text, size, fill, shadow=True):
    shadow = shadow and fill == 'white'
    fd, fl = ImageFont.truetype(DEVA, size), ImageFont.truetype(LATIN, int(size * 0.86))
    runs, cur, kind = [], "", None
    for ch in text:
        k = ch.isascii() and not ch.isspace()
        if ch.isspace(): k = kind if kind is not None else False
        if kind is None or k == kind: cur += ch
        else: runs.append((cur, kind)); cur = ch
        kind = k
    runs.append((cur, kind))
    tw = sum(d.textlength(t, font=fl if k else fd) for t, k in runs); x = cx - tw / 2
    for t, k in runs:
        f = fl if k else fd
        if shadow: d.text((x + 2, y + 2), t, font=f, fill=(0, 0, 0, 170))
        d.text((x, y), t, font=f, fill=fill); x += d.textlength(t, font=f)

def wrap(d, text, size, maxw):
    f = ImageFont.truetype(DEVA, size); lines, cur = [], ""
    for wd in text.split():
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur); return lines

def small_center(d, text, y, size, alpha=210):
    f = ImageFont.truetype(LATIN, size)
    lines, cur = [], ""
    for wd in text.split():
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) > W - 120 and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur)
    for ln in lines:
        w = d.textlength(ln, font=f); d.text(((W - w) / 2, y), ln, font=f, fill=(255, 255, 255, alpha)); y += size + 8

def layer(hook, cap):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for yy in range(320): d.line((0, yy, W, yy), fill=(0, 0, 0, int(110 * (1 - yy / 320))))
    for yy in range(720): d.line((0, H - 720 + yy, W, H - 720 + yy), fill=(0, 0, 0, int(170 * yy / 720)))
    small_center(d, "AI-generated creator", 62, 30)
    hl = wrap(d, hook, 88, W - 180); lh = 130; top = 150
    d.rounded_rectangle((50, top, W - 50, top + lh * len(hl) + 30), radius=36, fill=(0, 0, 0, 150))
    y = top + 18
    for ln in hl: draw_mixed(d, W / 2, y, ln, 88, "white"); y += lh
    cl = wrap(d, cap, 64, W - 140); y = 1400 - 45 * (len(cl) - 1)
    for ln in cl: draw_mixed(d, W / 2, y, ln, 64, "white"); y += 92
    fw = ImageFont.truetype(LATIN, 40); w = d.textlength(WATERMARK, font=fw)
    d.text(((W - w) / 2, H / 2 - 20), WATERMARK, font=fw, fill=(255, 255, 255, 95))
    small_center(d, DISC, 1800, 28)
    return im

def end_layer():
    im = Image.open("cards/end_beautilook.jpg").convert("RGBA").resize((W, H)); d = ImageDraw.Draw(im)
    draw_mixed(d, W / 2, 250, "90 दिन का हर्बल रूटीन", 84, "white")
    f = ImageFont.truetype(LATIN, 150); t = "DM Now"; w = d.textlength(t, font=f)
    d.text(((W - w) / 2 + 3, 1430 + 3), t, font=f, fill=(0, 0, 0, 170)); d.text(((W - w) / 2, 1430), t, font=f, fill=(255, 214, 102))
    draw_mixed(d, W / 2, 1650, "या कमेंट में CHART लिखो", 62, "white")
    fw = ImageFont.truetype(LATIN, 52); w = d.textlength(WATERMARK, font=fw)
    d.text(((W - w) / 2, 1770), WATERMARK, font=fw, fill=(255, 255, 255, 235))
    small_center(d, DISC, 1850, 24, 190)
    return im.convert("RGB")

def boundary(p):
    r = subprocess.run(["ffmpeg", "-i", p, "-vf", "select='gt(scene,0.2)',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    D = dur(p); ts = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    ts = [t for t in ts if 2.0 < t < D - 2.0]
    return ts[0] if ts else 3.65

def main():
    os.makedirs("tmp", exist_ok=True); os.makedirs("videos", exist_ok=True)
    url = open("ugc_proto/in_url.txt").read().strip()
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    open("tmp/ugc_in.mp4", "wb").write(urllib.request.urlopen(req, timeout=180).read())
    D = dur("tmp/ugc_in.mp4"); B = boundary("tmp/ugc_in.mp4"); aud = has_audio("tmp/ugc_in.mp4")
    print("ugc_overlay: input", round(D, 2), "s, cut at", round(B, 2), "s, audio:", aud)
    layer(HOOK1, CAP1).save("tmp/ugc_l1.png"); layer(HOOK2, CAP2).save("tmp/ugc_l2.png"); end_layer().save("tmp/ugc_end.png")
    fc = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1[b];"
          f"[b][1:v]overlay=0:0:enable='lt(t,{B:.2f})'[o1];[o1][2:v]overlay=0:0:enable='gte(t,{B:.2f})'[v]")
    cmd = ["ffmpeg", "-y", "-i", "tmp/ugc_in.mp4", "-i", "tmp/ugc_l1.png", "-i", "tmp/ugc_l2.png"]
    if not aud: cmd += ["-f", "lavfi", "-t", f"{D:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
    amap = "0:a" if aud else "3:a"
    cmd += ["-filter_complex", fc, "-map", "[v]", "-map", amap, "-af", "aresample=44100,loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ar", "44100", "-ac", "2", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-t", f"{D:.2f}", "tmp/ugc_main.mp4"]
    run(cmd)
    run(["ffmpeg", "-y", "-loop", "1", "-t", str(END_SECS), "-i", "tmp/ugc_end.png", "-f", "lavfi", "-t", str(END_SECS),
         "-i", "anullsrc=r=44100:cl=stereo", "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
         "-ar", "44100", "-ac", "2", "-shortest", "tmp/ugc_end.mp4"])
    run(["ffmpeg", "-y", "-i", "tmp/ugc_main.mp4", "-i", "tmp/ugc_end.mp4", "-filter_complex",
         "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium",
         "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT])
    print("done", OUT, round(dur(OUT), 1), "s")
