# -*- coding: utf-8 -*-
"""Cinematic UGC hybrid finisher: AI-creator hook clip (URL in ugc_proto/cine_a_url.txt) + overlays + the factory tail videos/cine_a_tail.mp4.
Run in CI after the tail is rendered:  python make_reel.py cine_a_tail ugc_cine"""
import os, urllib.request, ugc_overlay as U
# variant -> (hook box, spoken-line caption)   A = female "confession", B = male "skeptic"
V = {"a": ("शाम 5 बजे = बिस्कुट?", "शाम पाँच बजे, हाथ सीधे बिस्कुट पर।\nरोज़ की वही गलती!"),
     "b": ("हर्बल = सिर्फ़ बातें?", "मुझे लगता था ये हर्बल\nचीज़ें बस बातें हैं।")}
GRADE = "eq=contrast=1.05:saturation=1.07:gamma=0.98,noise=alls=4:allf=t,vignette=angle=PI/7"

def main():
    for v in V:
        if os.path.exists(f"ugc_proto/cine_{v}_url.txt"): one(v)

def one(v):
    HOOK, CAP = V[v]; OUT = f"videos/ugc_cine_{v}_hybrid.mp4"
    os.makedirs("tmp", exist_ok=True); os.makedirs("videos", exist_ok=True)
    url = open(f"ugc_proto/cine_{v}_url.txt").read().strip()
    open("tmp/cine_in.mp4", "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=180).read())
    D = U.dur("tmp/cine_in.mp4"); aud = U.has_audio("tmp/cine_in.mp4"); print("ugc_cine: clip", round(D, 2), "s audio", aud)
    U.layer(HOOK, CAP).save("tmp/cine_l.png")
    cmd = ["ffmpeg", "-y", "-i", "tmp/cine_in.mp4", "-i", "tmp/cine_l.png"]
    if not aud: cmd += ["-f", "lavfi", "-t", f"{D:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
    cmd += ["-filter_complex", f"[0:v]scale={U.W}:{U.H}:force_original_aspect_ratio=increase,crop={U.W}:{U.H},fps=30,setsar=1,{GRADE}[b];[b][1:v]overlay=0:0[v]",
            "-map", "[v]", "-map", "0:a" if aud else "2:a", "-af", "aresample=44100,loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "44100", "-ac", "2",
            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-t", f"{D:.2f}", f"tmp/cine_head_{v}.mp4"]
    U.run(cmd)
    U.run(["ffmpeg", "-y", "-i", f"tmp/cine_head_{v}.mp4", "-i", f"videos/cine_{v}_tail.mp4", "-filter_complex",
           f"[0:v]fps=30,setsar=1[a];[1:v]scale={U.W}:{U.H},fps=30,setsar=1[b];[0:a]aresample=44100[x];[1:a]aresample=44100[y];[a][x][b][y]concat=n=2:v=1:a=1[v][a]",
           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", OUT])
    print("done", OUT, round(U.dur(OUT), 1), "s")
