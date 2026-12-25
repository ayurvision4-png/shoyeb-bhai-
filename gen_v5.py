# batch v5 (exec'd from gen_v2.py after v4): 10 new UGC-arc reels, 5 products x 2 (A confession / B skeptic)
# Products: D3 spray, B12 spray, Calcium chewable, Shilajit gummy, Red Aloe Vera drink. Facts ONLY from the product slides
# (products_ds) + pdf3 notes. No prices, no disease / cure claims, slides with benefit claims are not shown.
# Voice: ElevenLabs Hindi voices (see v5_voices.json), a different pair each day. say-lines are cut from one take per voice.
D3S, B12S, CAS, SJS, ALS = ("products_ds/d3_spray", "products_ds/b12_spray", "products_ds/calcium_chewable",
                            "products_ds/shilajit_gummy", "products_ds/red_aloe_vera")
NEW5 = []
def add5(name, who, scenes, end_say):
    NEW5.append(name); r = reel(name, who, scenes); r["end_say"] = end_say; R.append(r)
E1, E2, E3, E4, E5 = ("फील गुड, लुक गुड, लिव बेटर!", "फील गुड, लुक गुड, लिव बेटर।", "फील गुड, लुक गुड, लिव बेटर !",
                      "फील गुड, लुक गुड, लिव बेटर...", "फील गुड। लुक गुड। लिव बेटर!")

# ---------------- Day 1: D3 Spray (f Kaira / m Umesh) ----------------
add5("u08a_d3_confess", "f", [
 uh("f", "मैं सुबह नौ से रात नौ तक अंदर रहती थी, और धूप? कभी गिनी ही नहीं!", "Main *subah 9 se raat 9 tak *andar rehti thi, aur *dhoop? Kabhi *ginti hi nahi!", ["FX_SHRUG", "OFFICE_IN"], ["SUBAH SE RAAT", "*DHOOP KAHAN?"]),
 us("f", "ऑफ़िस, घर, गाड़ी, फिर घर। धूप के लिए समय ही नहीं बचता।", "Office, ghar, gaadi, phir ghar. *Dhoop ke liye *time hi nahi bachta.", ["OFFICE_IN", "PHONE_IN"]),
 us("f", "और जब बाहर निकलो भी, तो शाम हो चुकी होती है।", "Aur jab *bahar niklo bhi, to *shaam ho chuki hoti hai.", ["STREET_IN", "EVE_IN"]),
 up("f", "टीमएक्स डी थ्री डेली ओरल स्प्रे: सनशाइन विटामिन, एक स्प्रे में।", "Teamex *D3 Daily Oral Spray: *sunshine vitamin, ek *spray mein.", [ph(D3S, 6), ph(D3S, 2)]),
 up("f", "बोतल हिलाइए, सीधे मुँह में स्प्रे कीजिए। चौबीस घंटे में चार स्प्रे से ज़्यादा नहीं।", "Bottle *hilaiye, seedha *muh mein spray. *24 ghante mein *4 spray se zyada nahi.", [ph(D3S, 3), ph(D3S, 2)]),
 uc("f", "आप दिन में कितनी धूप लेते हैं? कमेंट कीजिए, डी थ्री लिखिए!", "Aap din mein *kitni dhoop lete ho? Comment karo, *D3 likho!", ["FX_PRES", "WALK_IN"], "D3")], E1)
add5("u08b_d3_skeptic", "m", [
 uh("m", "स्प्रे वाला विटामिन? गोली ही ठीक है, ये क्या नया फ़ैशन है!", "Spray wala *vitamin? *Goli hi theek hai, ye kya *naya fashion!", ["FX_NO", "FX_POINT"], ["SPRAY WALA", "*VITAMIN?"]),
 us("f", "गोली निगलना हर किसी को पसंद नहीं। स्प्रे में बस मुँह में स्प्रे कीजिए।", "*Goli nigalna har kisi ko pasand nahi. Spray mein bas *muh mein spray.", ["FX_PRES", "FX_TALK"]),
 us("m", "और स्वाद कैसा है?", "Aur *swaad kaisa hai?", ["FX_THINK"]),
 up("f", "ब्लूबेरी फ़्लेवर है। बोतल हिलाइए और सीधे मुँह में स्प्रे कीजिए।", "*Blueberry flavour hai. Bottle *hilaiye aur seedha *muh mein spray.", [ph(D3S, 6), ph(D3S, 3)]),
 up("f", "चौबीस घंटे में चार स्प्रे से ज़्यादा नहीं। ये सप्लीमेंट है, धूप की जगह नहीं।", "*24 ghante mein *4 spray se zyada nahi. Ye *supplement hai, *dhoop ki jagah nahi.", [ph(D3S, 3), "WALK_IN"]),
 uc("m", "ठीक है, मैं भी देखता हूँ। आप क्या लेते हैं? कमेंट कीजिए, डी थ्री लिखिए!", "Theek hai, main bhi dekhta hoon. Aap *kya lete ho? Comment karo, *D3 likho!", ["FX_EXC", "FX_NAM"], "D3")], E1)

# ---------------- Day 2: B12 Spray (f Shivani / m Arjun) ----------------
add5("u09a_b12_confess", "m", [
 uh("m", "गोलियाँ निगलना मुझे कभी पसंद नहीं आया, और इसीलिए सप्लीमेंट हमेशा छूट जाते थे!", "*Goliyan nigalna mujhe kabhi pasand nahi aaya, isliye *supplement *chhoot jaate the!", ["FX_NO", "FX_THINK"], ["GOLI NIGALNA", "*NAPASAND?"]),
 us("m", "डिब्बा खुला रह जाता, गोली पानी के बिना अटकती, और रूटीन ही छूट जाता।", "Dabba khula reh jaata, *goli paani ke bina atakti, aur *routine hi chhoot jaata.", ["OFFICE_IN", "PHONE_IN"]),
 us("m", "भागदौड़ वाले दिन में रूटीन वही टिकता है जो आसान हो।", "*Bhaagdaud wale din mein *routine wahi tikta hai jo *aasan ho.", ["STREET_IN", "OFFICE_IN"]),
 up("m", "टीमएक्स बी ट्वेल्व डेली ओरल स्प्रे: गोली नहीं, बस स्प्रे।", "Teamex *B12 Daily Oral Spray: *goli nahi, bas *spray.", [ph(B12S, 6), ph(B12S, 2)]),
 up("m", "बोतल हिलाइए, सीधे मुँह में स्प्रे कीजिए। चौबीस घंटे में चार स्प्रे से ज़्यादा नहीं।", "Bottle *hilaiye, seedha *muh mein spray. *24 ghante mein *4 spray se zyada nahi.", [ph(B12S, 3), ph(B12S, 7)]),
 uc("m", "आप सप्लीमेंट कैसे लेते हैं, गोली या स्प्रे? कमेंट कीजिए, बी ट्वेल्व लिखिए!", "Aap supplement kaise lete ho, *goli ya *spray? Comment karo, *B12 likho!", ["FX_EXC", "FX_NAM"], "B12")], E2)
add5("u09b_b12_skeptic", "f", [
 uh("f", "स्प्रे से विटामिन? ये तो सिर्फ़ मार्केटिंग का नया तरीका है!", "Spray se *vitamin? Ye to *sirf marketing ka *naya tareeka hai!", ["FX_SHRUG", "FX_TALK"], ["SPRAY SE", "*VITAMIN?"]),
 us("m", "तरीका नया है, पर बात सीधी है। कुछ लोगों को गोली निगलना पसंद नहीं।", "*Tareeka naya hai, par baat *seedhi. Kuch logon ko *goli nigalna pasand nahi.", ["FX_POINT", "FX_EARS"]),
 us("f", "और इस्तेमाल कैसे करना है?", "Aur *istemaal kaise karna hai?", ["FX_PRES"]),
 up("m", "बोतल हिलाइए, मुँह में स्प्रे कीजिए। स्ट्रॉबेरी फ़्लेवर है, चौबीस घंटे में चार स्प्रे तक।", "Bottle *hilaiye, *muh mein spray. *Strawberry flavour, *24 ghante mein *4 spray tak.", [ph(B12S, 3), ph(B12S, 6)]),
 up("m", "ये सप्लीमेंट है, दवा नहीं। संतुलित खाना ज़रूरी है, और असर सबका अलग होता है।", "Ye *supplement hai, *dawai nahi. *Balanced khana zaroori hai, *asar sabka alag.", [ph(B12S, 7), "MEAL_IN"]),
 uc("f", "ठीक है, समझ आया। आप क्या सोचते हैं? कमेंट कीजिए, बी ट्वेल्व लिखिए!", "Theek hai, samajh aaya. Aap *kya sochte ho? Comment karo, *B12 likho!", ["FX_TALK", "FX_YES"], "B12")], E2)

# ---------------- Day 3: Calcium Chewable (f Swati / m Gautam) ----------------
add5("u10a_calcium_confess", "f", [
 uh("f", "मैं सोचती थी, कैल्शियम तो बस बड़ों की बात है। मुझे क्या ज़रूरत!", "Main sochti thi, *calcium to *bas badon ki baat hai. Mujhe kya *zaroorat!", ["FX_SHRUG", "ELDER_IN"], ["CALCIUM", "*BAS BADON KA?"]),
 us("f", "लेबल के हिसाब से कैल्शियम मज़बूत हड्डियों और दाँतों के लिए ज़रूरी है।", "*Label ke hisaab se *calcium *mazboot haddiyon aur daanton ke liye *zaroori hai.", ["FX_PRES", "MEAL_IN"]),
 us("f", "और भागदौड़ में दूध-दही भी कई बार छूट जाते हैं।", "Aur *bhaagdaud mein *doodh-dahi bhi kai baar chhoot jaate hain.", ["OFFICE_IN", "KIT_IN"]),
 up("f", "टीमएक्स कैल्शियम च्यूएबल: कैल्शियम सिट्रेट, विटामिन डी थ्री, मैग्नीशियम और ज़िंक।", "Teamex *Calcium Chewable: *calcium citrate, *vitamin D3, *magnesium aur *zinc.", [ph(CAS, 5), ph(CAS, 6)]),
 up("f", "पानी की ज़रूरत नहीं, बस चबाइए। लेबल के हिसाब से दिन में दो टैबलेट, मैंगो-वनिला स्वाद में।", "*Paani ki zaroorat nahi, bas *chabaiye. *Label ke hisaab se *din mein 2 tablet, *mango-vanilla swaad.", [ph(CAS, 3), ph(CAS, 2)]),
 uc("f", "आपके घर में रोज़ दूध कौन पीता है? कमेंट कीजिए, कैल्शियम लिखिए!", "Aapke ghar mein *roz doodh kaun peeta hai? Comment karo, *CALCIUM likho!", ["FX_PRES", "FX_TALK"], "CALCIUM")], E3)
add5("u10b_calcium_skeptic", "m", [
 uh("m", "क्या कैल्शियम की एक गोली से हड्डियाँ मज़बूत हो जाती हैं?", "Kya *calcium ki ek goli se *haddiyan mazboot ho jaati hain?", ["FX_STARE", "FX_POINT"], ["EK GOLI", "*MAZBOOT HADDI?"]),
 us("f", "एक गोली से जादू नहीं होता। हड्डियों के लिए खाना, धूप और कसरत, तीनों मायने रखते हैं।", "*Ek goli se jaadu nahi. Haddiyon ke liye *khana, *dhoop aur *kasrat, teeno *maayne rakhte hain.", ["FX_PRES", "FX_TALK"]),
 us("m", "तो फिर टैबलेट का काम क्या है?", "To phir *tablet ka *kaam kya hai?", ["FX_THINK"]),
 up("f", "रोज़ की ज़रूरत में सपोर्ट। इसमें कैल्शियम सिट्रेट, विटामिन डी थ्री, मैग्नीशियम और ज़िंक है।", "Roz ki *zaroorat mein *support. Isme *calcium citrate, *vitamin D3, *magnesium, *zinc.", [ph(CAS, 5), ph(CAS, 6)]),
 up("f", "चबाने वाली टैबलेट है, पानी नहीं चाहिए। लेबल के हिसाब से दिन में दो।", "*Chabane wali tablet hai, *paani nahi chahiye. *Label ke hisaab se din mein *2.", [ph(CAS, 3), ph(CAS, 2)]),
 uc("m", "ठीक है, खाना भी, धूप भी, और ज़रूरत हो तो सप्लीमेंट। कमेंट कीजिए, कैल्शियम लिखिए!", "Theek hai, *khana bhi, *dhoop bhi, aur zaroorat ho to *supplement. Comment karo, *CALCIUM likho!", ["FX_EXC", "FX_NAM"], "CALCIUM")], E3)

# ---------------- Day 4: Shilajit Gummy (f Paaro / m Niraj) ----------------
add5("u11a_shilajit_confess", "m", [
 uh("m", "मैंने सोचा था, शिलाजीत तो कड़वा, चिपचिपा, और पीना मुश्किल!", "Maine socha tha, *shilajit to *kadwa, chipchipa, *peena mushkil!", ["FX_SHOCK", "FX_THINK"], ["SHILAJIT =", "*KADWA?"]),
 us("m", "इसीलिए मैंने कभी शुरू ही नहीं किया। पुरानी सोच थी।", "Isliye maine kabhi *shuru hi nahi kiya. *Purani soch thi.", ["OFFICE_IN", "PHONE_IN"]),
 us("m", "फिर पता चला कि अब ये गमी के रूप में भी आता है।", "Phir pata chala ki ab ye *gummy ke roop mein bhi aata hai.", ["FX_EXC", "GYM"]),
 up("m", "टीमएक्स शिलाजीत गमी: शिलाजीत, काली मूसली, अश्वगंधा और इमली।", "Teamex *Shilajit Gummy: *shilajit, *kali musli, *ashwagandha aur *imli.", [ph(SJS, 5), ph(SJS, 6)]),
 up("m", "लेबल के हिसाब से, खाने के बाद एक गमी, दिन में दो बार। बताई मात्रा से ज़्यादा नहीं।", "*Label ke hisaab se, *khane ke baad *1 gummy, *din mein 2 baar. *Zyada nahi.", [ph(SJS, 3), ph(SJS, 1)]),
 uc("m", "आपने शिलाजीत कभी आज़माया है? कमेंट कीजिए, शिलाजीत लिखिए!", "Aapne *shilajit kabhi *aazmaya hai? Comment karo, *SHILAJIT likho!", ["FX_EXC", "FX_NAM"], "SHILAJIT")], E4)
add5("u11b_shilajit_skeptic", "f", [
 uh("f", "शिलाजीत तो बस पुराने ज़माने की चीज़ है, है ना?", "*Shilajit to bas *purane zamane ki cheez hai, hai na?", ["FX_SHRUG", "FX_TALK"], ["SHILAJIT", "*PURANA ZAMANA?"]),
 us("m", "पुराना ज़रूर है, पर अब नए रूप में, गमी में। स्वाद इमली का।", "*Purana zaroor hai, par ab *naye roop mein, *gummy mein. Swaad *imli ka.", ["FX_POINT", "FX_EARS"]),
 us("f", "और इसमें है क्या?", "Aur isme *hai kya?", ["FX_PRES"]),
 up("m", "शिलाजीत, काली मूसली, अश्वगंधा और इमली। दूध, नट्स, मूँगफली, सोया अलग से नहीं डाले गए।", "*Shilajit, *kali musli, *ashwagandha, *imli. *Doodh, nuts, moongfali, soya *alag se nahi.", [ph(SJS, 5), ph(SJS, 1)]),
 up("m", "खाने के बाद एक गमी, दिन में दो बार। ये सप्लीमेंट है, दवा नहीं।", "*Khane ke baad *1 gummy, *din mein 2 baar. Ye *supplement hai, *dawai nahi.", [ph(SJS, 3), ph(SJS, 6)]),
 uc("f", "ठीक है, समझ आया। आप क्या सोचते हैं? कमेंट कीजिए, शिलाजीत लिखिए!", "Theek hai, samajh aaya. Aap *kya sochte ho? Comment karo, *SHILAJIT likho!", ["FX_TALK", "FX_YES"], "SHILAJIT")], E4)

# ---------------- Day 5: Red Aloe Vera Drink (f Sanjh / m Rohit) ----------------
add5("u12a_aloe_confess", "f", [
 uh("f", "मेरे घर में एलोवेरा का पौधा था, और मैं बस उसे देखती रहती थी!", "Mere ghar mein *aloe vera ka paudha tha, aur main *bas dekhti rehti thi!", ["FX_SHRUG", "KIT_IN"], ["ALOE VERA KA", "*PAUDHA?"]),
 us("f", "जेल निकालना, छानना, पीना। इतनी मेहनत रोज़ कौन करे?", "*Gel nikaalna, chhanna, peena. Itni *mehnat roz kaun kare?", ["KIT_IN", "SPICE_IN"]),
 us("f", "इसीलिए वो पौधा बस दिखावे का रह गया।", "Isliye wo paudha *bas dikhave ka reh gaya.", ["OFFICE_IN", "PHONE_IN"]),
 up("f", "टीमएक्स रेड एलोवेरा ड्रिंक: एलोवेरा जूस, ग्वावा जूस और विटामिन सी।", "Teamex *Red Aloe Vera Drink: *aloe vera juice, *guava juice aur *vitamin C.", [ph(ALS, 1), ph(ALS, 3)]),
 up("f", "बड़े तीस मिलीलीटर, दिन में दो बार, एक गिलास पानी के साथ, खाने से पहले। बच्चे पंद्रह मिलीलीटर।", "*Bade *30 ml, *din mein 2 baar, *ek glass paani ke saath, *khane se pehle. *Bachche 15 ml.", [ph(ALS, 4), "WATER"]),
 uc("f", "आपके घर का एलोवेरा पौधा अब कहाँ है? कमेंट कीजिए, एलो लिखिए!", "Aapke ghar ka *aloe paudha ab *kahan hai? Comment karo, *ALOE likho!", ["FX_PRES", "FX_TALK"], "ALOE")], E5)
add5("u12b_aloe_skeptic", "m", [
 uh("m", "लाल एलोवेरा? एलोवेरा तो हरा होता है, ये क्या नया नाटक!", "*Laal aloe vera? Aloe vera to *hara hota hai, ye kya *naya natak!", ["FX_STARE", "FX_NO"], ["LAAL ALOE VERA?", "*HARA HOTA HAI!"]),
 us("f", "ये टीमएक्स का रेड एलोवेरा वेलनेस ड्रिंक है। लेबल पर एलोवेरा जूस, ग्वावा जूस और विटामिन सी लिखा है।", "Ye Teamex ka *Red Aloe Vera Wellness Drink hai. *Label par *aloe juice, *guava juice, *vitamin C likha hai.", ["FX_PRES", "FX_TALK"]),
 us("m", "और पीना कैसे है?", "Aur *peena kaise hai?", ["FX_THINK"]),
 up("f", "बड़े तीस मिलीलीटर, दिन में दो बार, एक गिलास पानी के साथ, खाने से पहले।", "*Bade *30 ml, *din mein 2 baar, *ek glass paani ke saath, *khane se pehle.", [ph(ALS, 4), "WATER"]),
 up("f", "बच्चों के लिए पंद्रह मिलीलीटर। ये वेलनेस ड्रिंक है, दवा नहीं।", "*Bachchon ke liye *15 ml. Ye *wellness drink hai, *dawai nahi.", [ph(ALS, 3), ph(ALS, 1)]),
 uc("m", "ठीक है, समझ आया। आप क्या सोचते हैं? कमेंट कीजिए, एलो लिखिए!", "Theek hai, samajh aaya. Aap *kya sochte ho? Comment karo, *ALOE likho!", ["FX_EXC", "FX_NAM"], "ALOE")], E5)
# product-matched end cards
EC5 = {"u08": "bone_d3", "u09": "nut_b12", "u10": "bone_calcium", "u11": "weak_shilajit", "u12": "dig_aloe"}
for _r in R:
    if _r["name"] in NEW5: _r["end_card"] = EC5[_r["name"][:3]]
print("v5 UGC reels:", NEW5)
