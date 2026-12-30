# -*- coding: utf-8 -*-
# batch v6 (exec'd from gen_v2.py after v5), Dec 27 viral fixes from the audit:
#  (a) hook-first SHORT re-cuts (~15 s) of the u08-u12 reels: same say-lines => audio cache hits, no new voice cost
#  (b) 6 "save-worthy desi checklist" reels (static list cards + voice + music, ~17 s, no product / disease / weight claims)
import copy
from list_data import LISTS, CTA_SAY, CTA_TXT, DISC
CUT6 = {"a": [0, 3, 5], "b": [0, 1, 5]}
SHORT6, LIST6 = [], []
for _r in list(R):
    if _r["name"] in NEW5:
        keep = CUT6[_r["name"][3]]
        _n = copy.deepcopy(_r); _n["name"] = _r["name"] + "_s"; _n["scenes"] = [_r["scenes"][i] for i in keep]
        R.append(_n); SHORT6.append(_n["name"])
for key, who, l1, l2, items, s0, t0, s1, t1, s2, t2 in LISTS:
    sc = [dict(v=who, say=s, txt=t, shots=[{"card": f"list_{key}_{k}"}], cap_y=1280) for k, (s, t) in enumerate(((s0, t0), (s1, t1), (s2, t2)))]
    sc.append(dict(v=who, say=CTA_SAY, txt=CTA_TXT, shots=[{"card": f"list_{key}_3"}], cap_y=1280, dm="DM NOW  •  CHART", small=DISC))
    _l = reel(key, who, sc); _l["voice_rate"] = "+12%"; R.append(_l); LIST6.append(key)
print("v6 shorts:", SHORT6, "lists:", LIST6)

# ---- cinematic UGC hybrid ad, Beautilook "confession" (Dec 31): AI-creator hook clip (vidIQ, rendered by ugc_cine.py) + this product tail
# tail = routine / herbs / honest line / CTA on the real product slides (no second face, so the creator stays one person)
_T = [
 ("एक दोस्त ने कहा, पहले पूरा रूटीन देख, फिर बोलना।", "Ek dost ne bola, *pehle poora *routine dekh, phir bolna.", [ph(BL, 2)]),
 ("ये ब्यूटीलुक है। सुबह दो टैबलेट, शाम पाँच बजे दो, और रात को एक।", "Ye *Beautilook hai. *Subah 2 tablet, *shaam 5 baje 2, *raat ko 1.", [ph(BL, 1)]),
 ("इसमें त्रिफला, एलोवेरा, अनानास, गुलाब और नींबू जैसी जड़ी-बूटियाँ हैं।", "Isme *triphala, *aloe vera, *anannas, *gulab aur *nimbu jaisi herbs hain.", [ph(BL, 3)]),
 ("नब्बे दिन का रूटीन है। नतीजे सबके अलग होते हैं।", "*90 din ka routine hai. *Nateeje sabke alag hote hain.", [ph(BL, 4)]),
]
_ts = [up("f", s, t, sh) for s, t, sh in _T]
_ts.append(uc("f", "पूरा चार्ट चाहिए? कमेंट में चार्ट लिखो, या अभी डीएम करो।", "Poora chart chahiye? Comment mein *CHART likho, ya abhi *DM karo.", [ph(BL, 1)], "CHART"))
_c = reel("cine_a_tail", "f", _ts); _c["voice_rate"] = "+6%"; R.append(_c)
print("v6 cine tail added")
# B (male skeptic) tail: same product scenes, male voice
_tb = [up("m", s, t, sh) for s, t, sh in _T]
_tb.append(uc("m", "पूरा चार्ट चाहिए? कमेंट में चार्ट लिखो, या अभी डीएम करो।", "Poora chart chahiye? Comment mein *CHART likho, ya abhi *DM karo.", [ph(BL, 1)], "CHART"))
_c = reel("cine_b_tail", "m", _tb); _c["voice_rate"] = "+6%"; R.append(_c)
