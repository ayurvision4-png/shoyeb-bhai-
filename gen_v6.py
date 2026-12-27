# -*- coding: utf-8 -*-
# batch v6 (exec'd from gen_v2.py after v5), Dec 27 viral fixes from the audit:
#  (a) hook-first SHORT re-cuts (~15 s) of the u08-u12 reels: same say-lines => audio cache hits, no new voice cost
#  (b) 6 "save-worthy desi checklist" reels (static list cards + voice + music, ~17 s, no product / disease / weight claims)
import copy
from list_data import LISTS, CTA_SAY, CTA_TXT, DISC
CUT6 = {"a": [0, 3, 5], "b": [0, 1, 3, 5]}; CUT6["u08b"] = [0, 1, 4, 5]
SHORT6, LIST6 = [], []
for _r in list(R):
    if _r["name"] in NEW5:
        keep = CUT6.get(_r["name"][:4]) or CUT6[_r["name"][3]]
        _n = copy.deepcopy(_r); _n["name"] = _r["name"] + "_s"; _n["scenes"] = [_r["scenes"][i] for i in keep]
        R.append(_n); SHORT6.append(_n["name"])
for key, who, l1, l2, items, s0, t0, s1, t1, s2, t2 in LISTS:
    sc = [dict(v=who, say=s, txt=t, shots=[{"card": f"list_{key}_{k}"}], cap_y=1280) for k, (s, t) in enumerate(((s0, t0), (s1, t1), (s2, t2)))]
    sc.append(dict(v=who, say=CTA_SAY, txt=CTA_TXT, shots=[{"card": f"list_{key}_3"}], cap_y=1280, dm="DM NOW  •  CHART", small=DISC))
    R.append(reel(key, who, sc)); LIST6.append(key)
print("v6 shorts:", SHORT6, "lists:", LIST6)
