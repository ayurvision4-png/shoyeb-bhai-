# batch v4 (exec'd from gen_v2.py after v3): UGC-arc product reels for Dec week 1 (7 products x 2 variations)
# A = "Confession / Mistake" (one voice, habit story, product shown only as label facts)
# B = "Skeptic" (two voices: doubter vs informed friend; honest limits, no result claims)
# Facts only from the product PDFs (products_ds slides + pdf3 notes). No prices, no cure/disease claims, no kg results.
def shp(*a):
    out = []
    for x in a:
        if x.startswith("@"): out.append({"card": x[1:]})
        elif x.startswith("photo:"): out.append({"photo": x[6:]})
        else: out.append({"clip": P[x].split("|")})
    return out
FB4, CY4 = 1000, 1400
SM4 = "Yeh ek wellness product hai. Results alag-alag ho sakte hain."
def us(who, say, txt, shots, **k): return dict(v=who, say=say, txt=txt, shots=shp(*shots), **k)
def uh(who, say, txt, shots, big): return us(who, say, txt, shots, big=big, big_y=FB4, big_size=100, cap_y=CY4)
def up(who, say, txt, shots): return us(who, say, txt, shots, cap_y=1390)
def uc(who, say, txt, shots, kw): return us(who, say, txt, shots, big=["COMMENT KARO", "*" + kw], big_y=FB4, big_size=100, cap_y=1390, dm=f"DM NOW  •  {kw}", small=SM4)
def ph(p, n): return f"photo:{p}/{n:02d}.jpg"
BL, ST, TD, BY, PR, SP, SB = ("products_ds/beautilook", "products_ds/slim_tea", "products_ds/tulsi_drops", "products/berry",
                              "products_ds/protein_powder", "products_ds/spirulina", "products_ds/sea_buckthorn")
NEW4 = []
def add(name, who, scenes): NEW4.append(name); R.append(reel(name, who, scenes))

# ---------------- Day 1: Beautilook ----------------
add("u01a_beauti_confess", "f", [
 uh("f", "मैं सालों तक एक गलती करती रही: शाम पाँच बजे की भूख में सीधा बिस्कुट!", "Main saalon ek *galti karti rahi: *shaam 5 baje ki bhookh mein seedha *biscuit!", ["FX_SHRUG", "STREET_IN"], ["SHAAM 5 BAJE", "*YE GALTI?"]),
 us("f", "वो भूख असल में क्यों लगती है? जवाब आख़िर में है, रुकिए।", "Wo bhookh asal mein *kyun lagti hai? *Jawab aakhir mein, ruko!", ["OFFICE_IN", "STAIRS"]),
 us("f", "दिन भर बैठे रहना, तनाव, और बेतरतीब खाना। ये हम सबकी कहानी है।", "Din bhar *baithna, *tension, aur *bekaar khana. Ye hum sabki kahani hai.", ["OFFICE_IN", "PHONE_IN"]),
 up("f", "ब्यूटीलुक का रूटीन देखिए: सुबह वन, शाम पाँच बजे टू, और रात को थ्री।", "Beautilook ka routine: subah *B1, shaam *5 baje *B2, raat *B3.", [ph(BL, 7), ph(BL, 6)]),
 up("f", "नब्बे दिन का हर्बल प्रोग्राम, मेटाबॉलिज़्म और पाचन के सपोर्ट के लिए। असर सबका अलग होता है।", "*90 din ka herbal program, *metabolism aur *pachan ke support ke liye. Asar sabka alag.", [ph(BL, 1), "YOGA_IN"]),
 uc("f", "आपको भूख कब लगती है? कमेंट में बताइए, और ब्यूटी लिखिए!", "Aapko bhookh *kab lagti hai? Comment mein batao, aur *BEAUTI likho!", ["FX_PRES", "FX_TALK"], "BEAUTI")])
add("u01b_beauti_skeptic", "m", [
 uh("m", "आयुर्वेदिक गोलियों से कुछ नहीं होता, सब मार्केटिंग है!", "Ayurvedic goliyon se *kuch nahi hota, sab *marketing hai!", ["FX_NO", "FX_POINT"], ["AYURVEDIC", "*SIRF MARKETING?"]),
 us("f", "ठीक है। पहले बताओ, वज़न बढ़ने की वजहें कितनी होती हैं?", "Theek hai. Pehle batao, *weight badhne ki *wajah kitni hoti hain?", ["FX_PRES", "FX_TALK"]),
 us("m", "बस ज़्यादा खाना, और क्या!", "Bas *zyada khana, aur kya!", ["FX_THINK"]),
 us("f", "नहीं। पाँच वजहें: धीमा मेटाबॉलिज़्म, तनाव, बैठे रहना, पोषण की कमी, और हार्मोन।", "Nahi. *5 wajah: *metabolism, *tension, *baithna, *poshan ki kami, *hormone.", ["OFFICE_IN", "YOGA_IN", "KIT_IN"]),
 up("f", "ब्यूटीलुक इसी मेटाबॉलिज़्म और पाचन को सपोर्ट करने वाला हर्बल प्रोग्राम है। जादू नहीं, रूटीन।", "Beautilook *metabolism aur *pachan ko support karne wala *herbal program hai. Jaadu nahi, *routine.", [ph(BL, 6), ph(BL, 7)]),
 uc("m", "ठीक है, मैं रूटीन समझता हूँ। आप भी ब्यूटी लिखिए!", "Theek hai, main *routine samajhta hoon. Aap bhi *BEAUTI likho!", ["FX_EXC", "FX_NAM"], "BEAUTI")])

# ---------------- Day 2: Slim Tea ----------------
add("u02a_slimtea_confess", "m", [
 uh("m", "मैं दिन में पाँच कप चीनी वाली चाय पीता था, और कहता था, थोड़ी सी है!", "Din mein *5 cup *cheeni wali chai, aur bolta tha, *thodi si hai!", ["FX_SHOCK", "CHAI_IN"], ["5 CUP CHAI", "*ROZ?"]),
 us("m", "चाय छोड़नी मुश्किल थी। तो सवाल बदला: चाय को ही हल्का बना लें तो?", "Chai chhodna mushkil tha. Sawal badla: chai ko hi *halka bana len to?", ["CHAI_IN", "KIT_IN"]),
 us("m", "ऊपर से दिन भर बैठे रहना। वही पुरानी कहानी।", "Upar se *din bhar baithna. *Wahi purani kahani.", ["OFFICE_IN", "PHONE_IN"]),
 up("m", "स्लिम टी में छह जड़ी-बूटियाँ: हिबिस्कस, सौंफ, दालचीनी, हल्दी, मुलेठी, अदरक।", "Slim Tea mein *6 herbs: hibiscus, saunf, dalchini, haldi, mulethi, adrak.", [ph(ST, 5), "HERBS"]),
 up("m", "एक चम्मच गर्म पानी में डालिए, छानिए, चुस्की लीजिए। कैफीन-फ्री।", "*1 chammach garam paani mein, chhaniye, *chuski lo. *Caffeine-free.", [ph(ST, 4), ph(ST, 7)]),
 uc("m", "आप दिन में कितने कप पीते हैं? कमेंट कीजिए, स्लिम लिखिए!", "Aap din mein *kitne cup piyo? Comment karo, *SLIM likho!", ["FX_EXC", "TEA"], "SLIM")])
add("u02b_slimtea_skeptic", "f", [
 uh("f", "स्लिम टी पीने से वज़न अपने आप घट जाता है, है ना?", "Slim Tea peene se *weight apne aap ghat jaata hai, hai na?", ["FX_SHRUG", "CHAI_IN"], ["SLIM TEA =", "*PATLA?"]),
 us("m", "नहीं! कोई भी चाय अकेले वज़न नहीं घटाती।", "*Nahi! Koi bhi chai *akele weight nahi ghatati.", ["FX_NO", "FX_POINT"]),
 us("f", "तो फिर फ़ायदा क्या है?", "To phir *fayda kya hai?", ["FX_TALK"]),
 up("m", "ये छह जड़ी-बूटियों वाली हल्की चाय है। चीनी वाली चाय की जगह एक बेहतर आदत।", "Ye *6 herbs wali halki chai hai. *Cheeni wali chai ki jagah *behtar aadat.", [ph(ST, 1), ph(ST, 5)]),
 up("f", "संतुलित खाना और रोज़ की सैर के साथ ये रूटीन का हिस्सा बनती है। कैफीन-फ्री भी है।", "*Balanced khana aur *roz ki sair ke saath ye *routine ka hissa hai. *Caffeine-free.", [ph(ST, 7), "WALK_IN"]),
 uc("f", "आप चाय में चीनी कितनी लेते हैं? कमेंट कीजिए, स्लिम लिखिए!", "Aap chai mein *cheeni kitni lete ho? Comment karo, *SLIM likho!", ["FX_PRES", "KIT_IN"], "SLIM")])

# ---------------- Day 3: Tulsi Drops ----------------
add("u03a_tulsi_confess", "f", [
 uh("f", "दादी रोज़ सुबह तुलसी चबाने को कहती थीं, और मैं हँसती थी!", "Dadi roz subah *tulsi chabane ko kehti thi, aur main *hansti thi!", ["FX_SHRUG", "ELDER_IN"], ["DADI KI BAAT", "*TULSI"]),
 us("f", "अब समझ आया, वो आदत यूँ ही नहीं थी। एक मिनट रुकिए।", "Ab samajh aaya, wo *aadat yun hi nahi thi. *Ek minute ruko.", ["ELDER_IN", "SPICE_IN"]),
 us("f", "आज पत्ते लाना, तोड़ना, धोना, इतना समय किसके पास है?", "Aaj *patte laana, todna, dhona, itna *time kiske paas hai?", ["OFFICE_IN", "KIT_IN"]),
 up("f", "तुलसी ड्रॉप्स में तुलसी की पाँच किस्में हैं: श्याम, राम, वन, अर्जक और कपूर।", "Tulsi Drops mein *5 kisme: shyam, ram, van, arjak, kapoor.", [ph(TD, 5), ph(TD, 1)]),
 up("f", "पैक के हिसाब से: बड़े चार बूँद, बच्चे दो बूँद, पानी में, दिन में दो बार।", "Pack ke hisaab se: *bade 4 boond, *bachche 2 boond, paani mein, *din mein 2 baar.", ["photo:products_ds/tulsi_drops/02c.jpg", ph(TD, 7)]),
 uc("f", "आपके घर में तुलसी की आदत कौन निभाता है? कमेंट कीजिए, तुलसी लिखिए!", "Aapke ghar mein *tulsi ki aadat kaun nibhata hai? Comment karo, *TULSI likho!", ["FX_PRES", "WALK_IN"], "TULSI")])
add("u03b_tulsi_skeptic", "m", [
 uh("m", "तुलसी की बूँदें? पत्ते खा लो, क्या ज़रूरत है!", "Tulsi ki boondein? *Patte kha lo, kya *zaroorat hai!", ["FX_POINT", "FX_NO"], ["TULSI DROPS?", "*PATTE KAAFI?"]),
 us("f", "पत्ते बहुत अच्छे हैं! पर रोज़ ताज़े मिलना, हर किस्म मिलना, आसान नहीं।", "Patte *bahut achhe hain! Par *roz taaze milna, *har kism milna, aasan nahi.", ["FX_PRES", "HERBS"]),
 up("f", "तुलसी ड्रॉप्स पाँच तरह की तुलसी का सुविधाजनक रूप है।", "Tulsi Drops *5 tarah ki tulsi ka *suvidhajanak roop hai.", [ph(TD, 5), ph(TD, 7)]),
 up("f", "पानी में डालिए और पी लीजिए। बड़े चार बूँद, दिन में दो बार, पैक के हिसाब से।", "Paani mein daaliye aur *pee lijiye. *Bade 4 boond, din mein 2 baar, *pack ke hisaab se.", ["photo:products_ds/tulsi_drops/02c.jpg", "WATER"]),
 us("m", "ठीक है, पत्ते भी अच्छे, और सुविधा के लिए बूँदें भी। समझ आया।", "Theek hai, *patte bhi achhe, aur *suvidha ke liye boondein bhi. Samajh aaya.", ["FX_THINK", "FX_EXC"]),
 uc("f", "आप सुबह तुलसी लेते हैं? कमेंट कीजिए, तुलसी लिखिए!", "Aap subah *tulsi lete ho? Comment karo, *TULSI likho!", ["FX_TALK", "WALK_IN"], "TULSI")])

# ---------------- Day 4: Berry Wellness Drink ----------------
add("u04a_berry_confess", "m", [
 uh("m", "सुबह उठते ही मेरी पहली चीज़ थी चाय, और कुछ नहीं!", "Subah uthte hi meri *pehli cheez thi *chai, aur kuch nahi!", ["FX_STARE", "CHAI_IN"], ["SUBAH KI", "*PEHLI CHEEZ?"]),
 us("m", "दिन की शुरुआत में शरीर को क्या दे रहा हूँ, ये मैंने कभी सोचा ही नहीं।", "Din ki shuruaat mein *body ko kya de raha hoon, ye kabhi *socha hi nahi.", ["WAKE", "COFFEE"]),
 us("m", "भागदौड़, देर से उठना, और नाश्ता भी छूट जाना। जाना-पहचाना लगता है?", "*Bhaagdaud, der se uthna, aur *naashta bhi chhoot jaana. *Jaana-pehchana?", ["OFFICE_IN", "PHONE_IN"]),
 up("m", "बेरी वेलनेस ड्रिंक में एकाई, ब्लूबेरी, गोजी, एल्डरबेरी, एलोवेरा और शहद है।", "Berry Wellness Drink mein *acai, blueberry, goji, elderberry, aloe aur *shahad.", [ph(BY, 7), ph(BY, 1)]),
 up("m", "तीस मिलीलीटर पानी में मिलाइए, सुबह खाली पेट। रूटीन का हिस्सा, दवा नहीं।", "*30 ml paani mein milaiye, *subah khaali pet. *Routine ka hissa, dawai nahi.", [ph(BY, 2), "WATER"]),
 uc("m", "आप सुबह सबसे पहले क्या लेते हैं? कमेंट कीजिए, बेरी लिखिए!", "Aap subah *sabse pehle kya lete ho? Comment karo, *BERRY likho!", ["FX_EXC", "FRUIT"], "BERRY")])
add("u04b_berry_skeptic", "f", [
 uh("f", "ड्रिंक तो सब एक जैसे होते हैं, है ना?", "Drink to sab *ek jaise hote hain, hai na?", ["FX_SHRUG", "FRUIT"], ["SAB DRINK", "*EK JAISE?"]),
 up("m", "लेबल पढ़ना शुरू कीजिए। बेरी वेलनेस ड्रिंक में एकाई, ब्लूबेरी, गोजी, एल्डरबेरी है।", "*Label padhna shuru karo. Berry Drink mein *acai, blueberry, goji, elderberry.", [ph(BY, 7), ph(BY, 1)]),
 us("f", "और पीना कैसे है? दवा है क्या?", "Aur *peena kaise hai? *Dawai hai kya?", ["FX_TALK"]),
 up("m", "तीस मिलीलीटर पानी में, सुबह खाली पेट। ये वेलनेस ड्रिंक है, दवा नहीं।", "*30 ml paani mein, *subah khaali pet. Ye *wellness drink hai, *dawai nahi.", [ph(BY, 2), "WATER"]),
 up("m", "असर सबका अलग होता है। रोज़ की रूटीन ही असली चीज़ है।", "*Asar sabka alag hota hai. *Roz ki routine hi *asli cheez hai.", [ph(BY, 1), "FRUIT"]),
 uc("f", "आप सुबह क्या पीते हैं? कमेंट कीजिए, बेरी लिखिए!", "Aap subah *kya peete ho? Comment karo, *BERRY likho!", ["FX_PRES", "WATER"], "BERRY")])

# ---------------- Day 5: Protein Powder ----------------
add("u05a_protein_confess", "f", [
 uh("f", "मेरी थाली में रोटी-चावल पूरा था, पर प्रोटीन? ये मैंने कभी गिना ही नहीं!", "Meri thaali mein roti-chawal poora tha, par *protein? Kabhi *ginna hi nahi!", ["FX_SHRUG", "MEAL_IN"], ["THAALI MEIN", "*PROTEIN KITNA?"]),
 us("f", "और मुझे लगता था, प्रोटीन तो बस जिम वालों का मामला है।", "Aur mujhe lagta tha, protein *bas gym walon ka *mamla hai.", ["GYM", "RUN"]),
 us("f", "दाल, पनीर, दूध, ये अच्छे स्रोत हैं। पर रोज़ की ज़रूरत पूरी करना, कभी मुश्किल होता है।", "*Dal, paneer, doodh achhe sources hain. Par *roz ki zaroorat *poori karna, kabhi mushkil.", ["KIT_IN", "MEAL_IN", "OFFICE_IN"]),
 up("f", "टीमएक्स प्रोटीन पाउडर: चॉकलेट फ़्लेवर, पैंतीस प्रतिशत प्रोटीन, और शुगर-फ़्री।", "Teamex Protein Powder: *chocolate flavour, *35% protein, aur *sugar-free.", [ph(PR, 6), ph(PR, 5)]),
 up("f", "गुनगुना पानी या दूध लीजिए, पाउडर लेबल के हिसाब से डालिए, और अच्छे से शेक कीजिए।", "*Gunguna paani ya doodh, powder *label ke hisaab se, aur *achhe se shake.", [ph(PR, 2), "MILK"]),
 uc("f", "आप रोज़ कितना प्रोटीन लेते हैं? पता नहीं? कमेंट कीजिए, प्रोटीन लिखिए!", "Aap roz *kitna protein lete ho? Pata nahi? Comment karo, *PROTEIN likho!", ["FX_PRES", "FX_TALK"], "PROTEIN")])
add("u05b_protein_skeptic", "m", [
 uh("m", "प्रोटीन पाउडर तो सिर्फ़ जिम वाले लेते हैं, हमें क्या!", "Protein powder to *sirf gym wale lete hain, *humein kya!", ["FX_NO", "GYM"], ["PROTEIN POWDER", "*SIRF GYM WALON KA?"]),
 us("f", "ज़रूरी नहीं। प्रोटीन हर किसी के रोज़ के खाने का हिस्सा है।", "*Zaroori nahi. Protein *har kisi ke roz ke khane ka *hissa hai.", ["FX_PRES", "FX_TALK"]),
 us("m", "पर हम दाल-पनीर तो खाते हैं ना!", "Par hum *dal-paneer to khaate hain na!", ["FX_POINT"]),
 up("f", "वो अच्छे हैं, पर रोज़ पूरा करना आसान नहीं। पाउडर मदद के लिए है, खाने की जगह नहीं।", "Wo *achhe hain, par *roz poora karna aasan nahi. Powder *madad ke liye, *khane ki jagah nahi.", [ph(PR, 6), "MEAL_IN"]),
 up("f", "टीमएक्स प्रोटीन पाउडर: चॉकलेट, पैंतीस प्रतिशत प्रोटीन, शुगर-फ़्री।", "Teamex Protein: *chocolate, *35% protein, *sugar-free.", [ph(PR, 5), ph(PR, 4)]),
 uc("m", "ठीक है, समझ आया। आप क्या सोचते हैं? कमेंट कीजिए, प्रोटीन लिखिए!", "Theek hai, samajh aaya. Aap *kya sochte ho? Comment karo, *PROTEIN likho!", ["FX_EXC", "FX_NAM"], "PROTEIN")])

# ---------------- Day 6: Spirulina ----------------
add("u06a_spirulina_confess", "m", [
 uh("m", "हफ़्ते में एक बार सलाद खाकर मैं सोचता था, हरा पोषण पूरा!", "Hafte mein *ek baar salad khaakar sochta tha, *hara poshan poora!", ["FX_THINK", "VEG"], ["HARA POSHAN", "*POORA?"]),
 us("m", "सच ये है कि रोज़ की थाली में हरापन अक्सर कम पड़ जाता है।", "Sach ye hai ki roz ki thaali mein *harapan *aksar kam pad jaata hai.", ["MEAL_IN", "VEG"]),
 us("m", "भागदौड़ में सलाद काटने का समय किसके पास है?", "*Bhaagdaud mein salad kaatne ka *time kiske paas hai?", ["OFFICE_IN", "PHONE_IN"]),
 up("m", "स्पिरुलिना एक हरी शैवाल है, और ये टैबलेट रूप में आती है।", "*Spirulina ek *hari shaival hai, aur *tablet roop mein aati hai.", [ph(SP, 6), ph(SP, 7)]),
 up("m", "लेबल के हिसाब से दो टैबलेट नाश्ते के साथ, दो डिनर के साथ।", "*Label ke hisaab se *2 tablet naashte ke saath, *2 dinner ke saath.", [ph(SP, 1), "FRUIT"]),
 uc("m", "आपकी थाली में हरा कितना है? कमेंट कीजिए, स्पिरु लिखिए!", "Aapki thaali mein *hara kitna hai? Comment karo, *SPIRU likho!", ["FX_EXC", "VEG"], "SPIRU")])
add("u06b_spirulina_skeptic", "f", [
 uh("f", "स्पिरुलिना? ये तो इंस्टाग्राम वालों का नया फ़ैशन है!", "Spirulina? Ye to *Instagram walon ka naya *fashion hai!", ["FX_SHRUG", "FX_TALK"], ["SPIRULINA", "*BAS FASHION?"]),
 us("m", "फ़ैशन नहीं, पर जादू भी नहीं। ये एक हरी शैवाल है, जिसका सप्लीमेंट बनता है।", "*Fashion nahi, par *jaadu bhi nahi. Ye ek *hari shaival hai, jiska *supplement banta hai.", ["FX_POINT", "FX_EARS"]),
 up("m", "टीमएक्स स्पिरुलिना टैबलेट, साठ टैबलेट का पैक।", "Teamex Spirulina Tablet, *60 tablet ka pack.", [ph(SP, 6), ph(SP, 7)]),
 us("f", "और इसे लेना कैसे है? क्या ये सब्ज़ियों की जगह ले लेगा?", "Aur *lena kaise hai? Kya ye *sabziyon ki jagah le lega?", ["FX_PRES", "VEG"]),
 up("m", "नहीं, ये सप्लीमेंट है, खाने की जगह नहीं। लेबल के हिसाब से, नाश्ते और डिनर के साथ।", "*Nahi, ye *supplement hai, *khane ki jagah nahi. *Label ke hisaab se, naashte aur dinner ke saath.", [ph(SP, 1), "MEAL_IN"]),
 uc("f", "आप सप्लीमेंट लेते हैं? कमेंट कीजिए, स्पिरु लिखिए!", "Aap *supplement lete ho? Comment karo, *SPIRU likho!", ["FX_TALK", "VEG"], "SPIRU")])

# ---------------- Day 7: Sea Buckthorn Wellness Drink ----------------
add("u07a_seabuck_confess", "f", [
 uh("f", "सर्दी आ गई, और मेरी इम्यूनिटी रूटीन? कल से शुरू!", "Sardi aa gayi, aur meri *immunity routine? *Kal se shuru!", ["FX_SHRUG", "EVE_IN"], ["KAL SE", "*SHURU!"]),
 us("f", "वो कल कभी आता ही नहीं। मुझे भी यही समझ आया।", "Wo *kal kabhi aata hi nahi. Mujhe bhi *yahi samajh aaya.", ["ELDER_IN", "KIT_IN"]),
 us("f", "काढ़ा बनाना, छानना, रोज़ सुबह। सच में मेहनत लगती है।", "*Kaadha banana, chhanna, *roz subah. Sach mein *mehnat lagti hai.", ["KIT_IN", "SPICE_IN"]),
 up("f", "सी बकथॉर्न वेलनेस ड्रिंक में हिमालयन सी बकथॉर्न, हल्दी, अश्वगंधा, गिलोय और शतावरी है। चीनी अलग से नहीं।", "Sea Buckthorn Drink mein *Himalayan sea buckthorn, haldi, ashwagandha, giloy, shatavari. *No added sugar.", [ph(SB, 7), ph(SB, 6)]),
 up("f", "तीस मिलीलीटर ड्रिंक, तीस मिलीलीटर गुनगुना पानी, सुबह या शाम।", "*30 ml drink, *30 ml gunguna paani, *subah ya shaam.", [ph(SB, 2), "WATER"]),
 uc("f", "आपकी सर्दी की रूटीन क्या है? कमेंट कीजिए, सी लिखिए!", "Aapki *sardi ki routine kya hai? Comment karo, *SEA likho!", ["FX_PRES", "WALK_IN"], "SEA")])
add("u07b_seabuck_skeptic", "m", [
 uh("m", "इम्यूनिटी वाली सारी चीज़ें एक जैसी हैं, बस नाम अलग!", "Immunity wali saari cheezein *ek jaisi hain, bas *naam alag!", ["FX_NO", "FX_POINT"], ["IMMUNITY", "*SAB EK JAISA?"]),
 us("f", "पहले एक सच: कोई ड्रिंक बीमारी नहीं रोकता। ये बस रोज़ की रूटीन को सपोर्ट करता है।", "Pehle ek *sach: koi drink *bimari nahi rokta. Ye bas *routine ko support karta hai.", ["FX_PRES", "FX_TALK"]),
 us("m", "तो इसमें ख़ास क्या है?", "To isme *khaas kya hai?", ["FX_THINK"]),
 up("f", "हिमालयन सी बकथॉर्न, हल्दी, अश्वगंधा, गिलोय, शतावरी, और चीनी अलग से नहीं।", "*Himalayan sea buckthorn, haldi, ashwagandha, giloy, shatavari, *no added sugar.", [ph(SB, 6), ph(SB, 5)]),
 up("f", "तीस मिलीलीटर ड्रिंक और तीस मिलीलीटर गुनगुना पानी, सुबह या शाम।", "*30 ml drink aur *30 ml gunguna paani, *subah ya shaam.", [ph(SB, 2), ph(SB, 7)]),
 uc("m", "ठीक है, समझ आया। आप क्या लेते हैं? कमेंट कीजिए, सी लिखिए!", "Theek hai, samajh aaya. Aap *kya lete ho? Comment karo, *SEA likho!", ["FX_EXC", "FX_NAM"], "SEA")])
# product-matched end cards (brand tagline stays)
EC4 = {"u01": "end_beautilook", "u02": "end_slimtea", "u03": "imm_tulsi", "u04": "weak_berry", "u05": "nut_protein", "u06": "nut_spirulina", "u07": "imm_sea"}
for _r in R:
    if _r["name"] in NEW4: _r["end_card"] = EC4[_r["name"][:3]]
print("v4 UGC reels:", NEW4)
