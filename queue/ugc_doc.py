# -*- coding: utf-8 -*-
"""Builds ugc-week1-scripts.md: Step-3 scene tables + IG/FB captions for the 14 week-1 UGC reels.
Timecodes are approximate (split of the real video length by spoken-text length)."""
import json, subprocess, os, sys
R = json.load(open("reels.json", encoding="utf8"))
R = {x["name"]: x for x in (R if isinstance(R, list) else R.get("reels", []))}
C = json.load(open("queue/captions_u.json", encoding="utf8"))
VIS = {"FX_SHRUG": "Indian person shrugs to camera", "FX_NO": "head shake / no gesture", "FX_POINT": "pointing at camera", "FX_PRES": "presenting to camera",
       "FX_TALK": "talking to camera", "FX_THINK": "thinking pose", "FX_EXC": "excited reaction", "FX_NAM": "namaste smile", "FX_STARE": "blank morning stare",
       "FX_SHOCK": "shocked reaction", "FX_EARS": "listening", "STREET_IN": "Indian street / evening", "OFFICE_IN": "Indian office / desk", "PHONE_IN": "scrolling phone",
       "CHAI_IN": "chai being made / poured", "KIT_IN": "kitchen routine", "MEAL_IN": "Indian thaali / meal", "ELDER_IN": "elders at home", "SPICE_IN": "spices / herbs",
       "WALK_IN": "evening walk", "YOGA_IN": "yoga / stretch", "EVE_IN": "winter evening", "STAIRS": "climbing stairs", "HERBS": "herbs close-up", "WATER": "water glass",
       "FRUIT": "fruit / berries", "VEG": "green vegetables", "GYM": "gym", "RUN": "running", "MILK": "milk glass", "WAKE": "waking up", "COFFEE": "morning cup", "TEA": "tea cup"}
def vis(sh):
    if "card" in sh: return "card " + sh["card"]
    if "photo" in sh: return "product slide " + os.path.basename(sh["photo"]).split(".")[0] + " (" + sh["photo"].split("/")[1] + ")"
    k = sh.get("clip"); return "stock clip"
PURP_A = ["Hook: pattern interrupt + self-confession", "Open loop (answer promised at end)", "Problem agitation: 'this is me too'", "Discovery: label facts", "How to use (label)", "Payoff + comment keyword CTA"]
PURP_B = ["Hook: objection the viewer already has", "Counter-claim: curiosity gap", "Skeptic's question (identification)", "Facts from the label", "Honest limit / how to use", "Payoff + comment keyword CTA"]
def dur(n):
    p = f"reels2/{n}.mp4"
    if not os.path.exists(p): return None
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode().strip())
IG = {1:("17:45","22:00"),2:("13:30","22:00"),3:("17:00","21:00"),4:("12:30","19:00"),5:("11:30","17:00"),6:("13:00","18:00"),7:("16:10","21:50")}
FB = {1:("10:30","17:20"),2:("11:10","19:40"),3:("10:45","17:05"),4:("11:15","18:30"),5:("10:00","18:00"),6:("10:30","18:30"),7:("10:15","17:15")}
sched = ["## Proposed schedule (IST) - needs your APPROVE", "", "A = Confession, B = Skeptic. A/B swap slot order every other day so timing and format are not mixed up.", "",
         "| Day | Product | IG slot 1 | IG slot 2 | FB slot 1 | FB slot 2 | Keyword |", "|---|---|---|---|---|---|---|"]
names = list(C.keys())
for d in range(1, 8):
    a, b = names[2*d-2], names[2*d-1]
    if d % 2 == 0: a, b = b, a
    sched.append(f"| Dec {d} | {C[a]['product']} | {a[:4]} {IG[d][0]} | {b[:4]} {IG[d][1]} | {a[:4]} {FB[d][0]} | {b[:4]} {FB[d][1]} | {C[a]['keyword']} |")
sched += ["", "Videos: https://raw.githubusercontent.com/ayurvision4-png/shoyeb-bhai-/main/reels2/<name>.mp4", ""]
out = ["# Week-1 UGC reels (Dec 1–7): scripts, scene tables, captions", "",
       "Format: A = Confession / Mistake, B = Skeptic Turned Believer. 7 products x 2 variations = 14 reels. Facts only from the product PDFs. No prices, no cure or result claims. Timecodes are approximate.", ""] + sched
for n, c in C.items():
    r = R[n]; D = dur(n) or 24.0
    sc = r["scenes"]; w = [max(8, len(s.get("say", ""))) for s in sc]; tot = sum(w)
    end = 1.0 if r.get("end_card") else 0
    t = 0.0; rows = []
    purp = PURP_A if "confess" in n else PURP_B
    for i, s in enumerate(sc):
        d = (D - end) * w[i] / tot
        a, b = t, t + d; t = b
        v = " + ".join(vis(x) for x in s.get("shots", [])[:3])
        big = " / ".join(x.lstrip("*") for x in s["big"]) if s.get("big") else ""
        txt = s.get("txt", "").replace("*", "")
        rows.append(f"| {a:0.0f}–{b:0.0f}s | {v} | {s.get('say','')} | {(big + ' | ' if big else '') + txt} | {purp[min(i,5)]} |")
    out += [f"## {c['day']} · {c['product']} · {n} ({D:0.0f}s)", "", "| Timecode | Visual | Spoken VO (Hindi) | On-screen text | Retention purpose |", "|---|---|---|---|---|"] + rows
    out += [f"| end | {r.get('end_card')} product card | फील गुड, लुक गुड, लिव बेटर! | Feel Good, Look Good, Live Better! | Brand close |", "",
            "**Instagram caption**", "```", c["ig"], "```", "**Facebook caption**", "```", c["fb"], "```", "**First comment (IG)**", "```", c["first_comment"], "```",
            f"**Alt text:** {c['alt']}", ""]
open("ugc-week1-scripts.md", "w", encoding="utf8").write("\n".join(out))
print("written", len(out), "lines")
