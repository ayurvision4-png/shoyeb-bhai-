# Builds audio_cuts.json (ElevenLabs takes + word timestamps -> per-line cut points) and appends vidIQ per-line urls to audio_urls.tsv
import json, glob, os, sys
TR = "/root/.claude/projects/-home-claude/5c3e60dd-1ab0-5d8b-a655-139823d1f901/tool-results/"
SESS = {"cvynHG8ZCxpphH1ZRPxN":("u08a_d3_confess","f"),"HzIlRj6SBlhIKw0sSbta":("u08b_d3_skeptic","f"),"1oT8Wfpdd03pua8cBs3T":("u08b_d3_skeptic","m"),
 "JntAHf7kkZsHeGC7mzEj":("u09a_b12_confess","m"),"fNDWWygCrcwthp9wQc0i":("u09b_b12_skeptic","f"),"XwEENtY8UCiaNEDn4S87":("u09b_b12_skeptic","m"),
 "F1GYzKZBEFvOmnQPUo6r":("u10a_calcium_confess","f"),"oz2P0L4HqT2m83gKzLUF":("u10b_calcium_skeptic","f"),"z89w76tj3wAsWZqChx9H":("u10b_calcium_skeptic","m"),
 "PwefCq8OYtwgbXRmvKHz":("u11a_shilajit_confess","m"),"MqRbH43wQeTbPGAjOCsT":("u11b_shilajit_skeptic","f"),"m0TS8lnhEMGfZMa2Lu8e":("u11b_shilajit_skeptic","m"),
 "CGdjnPPXM21nneZ1jTBc":("u12a_aloe_confess","f"),"D7zYR1Fvv8gcpKsdcwMz":("u12b_aloe_skeptic","f"),"xAk32t52QeRDOknEVQDE":("u12b_aloe_skeptic","m")}
# first female call of each day carries that day's end_say (appended after the reel's own lines)
END_ON = {("u08a_d3_confess","f"),("u09b_b12_skeptic","f"),("u10a_calcium_confess","f"),("u11b_shilajit_skeptic","f"),("u12a_aloe_confess","f")}
reels = {r["name"]: r for r in json.load(open("reels.json", encoding="utf8"))}
cuts, bad = [], []
for f in glob.glob(TR + "*.txt"):
    try: d = json.load(open(f, encoding="utf8"))
    except Exception: continue
    if not isinstance(d, dict) or not d.get("session_ids") or d["session_ids"][0] not in SESS: continue
    name, v = SESS[d["session_ids"][0]]
    if not d.get("media"): bad.append((name, v, "no media (failed)")); continue
    m = d["media"][0]; words = [w for w in m["words"] if w.get("type", "word") == "word"]
    r = reels[name]; lines = [s["say"] for s in r["scenes"] if s["v"] == v]
    if (name, v) in END_ON: lines.append(r["end_say"])
    exp = " ".join(lines).split()
    if len(exp) != len(words): bad.append((name, v, f"token mismatch exp {len(exp)} got {len(words)}")); continue
    out, i = [], 0
    for ln in lines:
        n = len(ln.split()); a, b = i, i + n - 1; i += n
        prev_end = words[a-1]["end"] if a else None; nxt = words[b+1]["start"] if b + 1 < len(words) else None
        s = words[a]["start"] - (min(0.12, (words[a]["start"] - prev_end) / 2) if prev_end is not None else 0.10)
        e = words[b]["end"] + (min(0.15, (nxt - words[b]["end"]) / 2) if nxt is not None else 0.25)
        out.append({"text": ln, "start": round(max(0, s), 3), "end": round(e, 3)})
    cuts.append({"call": f"{name}:{v}", "url": d["generation_links"][0]["download_url"], "fallback": d["generation_links"][0].get("fallback_download_url"), "lines": out})
json.dump(cuts, open("audio_cuts.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("cut takes:", len(cuts), "lines:", sum(len(c["lines"]) for c in cuts)); print("PROBLEMS:", bad)
