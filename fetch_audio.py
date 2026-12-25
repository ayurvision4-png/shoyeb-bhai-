import urllib.request, zlib, os, json, subprocess, tempfile
os.makedirs("audio", exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0"}
def get(url, dst):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r, open(dst, "wb") as f: f.write(r.read())
# 1) per-line files (text<TAB>url)
for ln in open("audio_urls.tsv", encoding="utf-8"):
    if "\t" not in ln: continue
    text, url = ln.rstrip("\n").split("\t", 1)
    p = f"audio/{zlib.crc32(text.encode()):08x}.mp3"
    if os.path.exists(p) and os.path.getsize(p) > 1000: continue
    try: get(url, p); print("ok", p, os.path.getsize(p))
    except Exception as e: print("FAIL", p, e)
# 2) one long take per voice -> cut into per-line files using word timestamps (audio_cuts.json)
if os.path.exists("audio_cuts.json"):
    for t in json.load(open("audio_cuts.json", encoding="utf8")):
        todo = [l for l in t["lines"] if not (os.path.exists(f"audio/{zlib.crc32(l['text'].encode()):08x}.mp3") and os.path.getsize(f"audio/{zlib.crc32(l['text'].encode()):08x}.mp3") > 1000)]
        if not todo: continue
        src = tempfile.mktemp(suffix=".mp3"); ok = False
        for u in (t["url"], t.get("fallback")):
            if not u: continue
            try: get(u, src); ok = os.path.getsize(src) > 5000
            except Exception as e: print("TAKE FAIL", t["call"], str(e)[:100])
            if ok: break
        if not ok: print("TAKE UNAVAILABLE", t["call"]); continue
        for l in todo:
            p = f"audio/{zlib.crc32(l['text'].encode()):08x}.mp3"; d = l["end"] - l["start"]
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(l["start"]), "-t", f"{d:.3f}", "-i", src,
                            "-af", f"afade=t=in:d=0.012,afade=t=out:st={max(0, d-0.03):.3f}:d=0.03", "-c:a", "libmp3lame", "-q:a", "2", p])
            print("cut", t["call"], p, round(d, 2), "s", os.path.getsize(p) if os.path.exists(p) else "MISSING")
