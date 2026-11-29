# -*- coding: utf-8 -*-
"""Captions for the week-1 UGC reels (u01a..u07b). IG: keyword-first hook, comment question + keyword trigger, 5 hashtags.
FB: story-driven, sound-off friendly. Facts only from product PDFs. No prices, no cure/result claims."""
import json
PROD = "Yeh ek wellness product hai, dawai nahi. Results alag-alag ho sakte hain. Apne doctor ki salah zaroor lein."
AI = "🤖 Is video ki voice aur visuals AI/stock footage se bane hain."
WA = "7596985205"

# name: (day, product, hook, kw, deva, question, KW, send, tags, fb_story, alt)
D = {
 "u01a_beauti_confess": ("Dec 1", "Beautilook",
  "Shaam 5 baje ki bhookh = seedha biscuit? Main bhi yahi karti thi 😅",
  "Beautilook 90-din ka herbal routine: metabolism aur pachan ke support ke liye. Subah B1, shaam 5 baje B2, raat B3.",
  "ब्यूटीलुक 90 दिन का हर्बल प्रोग्राम: मेटाबॉलिज़्म और पाचन के सपोर्ट के लिए।",
  "Aapko bhookh kab lagti hai? Comment mein batao 👇", "BEAUTI", "Us dost ko bhejo jo 5 baje biscuit dhoondhta hai",
  ["#beautilook", "#herbalroutine", "#metabolism", "#healthtipshindi", "#ayurveda"],
  "Shaam 5 baje office mein bhookh lagti hai aur haath seedha biscuit ke dabbe pe jaata hai. Din bhar baithna, tension, bekaar khana: ye hum sabki kahani hai.\n\nBeautilook ek 90-din ka herbal program hai jo metabolism aur pachan ko support karne ke liye bana hai: subah 2 tablet (B1), shaam 5 baje 2 tablet (B2), raat ko 1 tablet (B3). Jaadu nahi, routine.",
  "Ek mahila office ki seedhiyon par shaam ki bhookh ke baare mein baat karti hai, phir Beautilook ka subah-shaam-raat routine dikhaya jaata hai."),
 "u01b_beauti_skeptic": ("Dec 1", "Beautilook",
  "'Ayurvedic goli = sirf marketing'? Pehle ye 5 wajah dekho 👀",
  "Weight badhne ki 5 wajah: dheema metabolism, tension, baithna, poshan ki kami, hormone. Beautilook herbal program metabolism aur pachan ko support karta hai.",
  "वज़न बढ़ने की 5 वजहें और ब्यूटीलुक हर्बल रूटीन: मेटाबॉलिज़्म और पाचन सपोर्ट।",
  "Aap kya sochte ho, sirf marketing ya routine? Comment karo 👇", "BEAUTI", "Us dost ko bhejo jo har ayurvedic cheez ko marketing kehta hai",
  ["#beautilook", "#herbalroutine", "#metabolism", "#healthtipshindi", "#ayurveda"],
  "\"Ayurvedic goliyon se kuch nahi hota, sab marketing hai.\" Ye baat hum sabne suni hai, shayad boli bhi hai.\n\nPar weight badhne ki wajah ek nahi hoti: dheema metabolism, tension, din bhar baithna, poshan ki kami aur hormone. Beautilook inhi mein se metabolism aur pachan ko support karne wala 90-din ka herbal program hai. Jaadu nahi, routine.",
  "Do log baat karte hain: ek ayurvedic goliyon par shak karta hai, doosri weight badhne ki 5 wajah batati hai aur Beautilook routine dikhati hai."),
 "u02a_slimtea_confess": ("Dec 2", "Slim Tea",
  "Din mein 5 cup cheeni wali chai, aur bolta tha 'thodi si hai' ☕😅",
  "Slim Tea: 6 herbs (hibiscus, saunf, dalchini, haldi, mulethi, adrak). 1 chammach garam paani mein, chhaniye, chuski lo. Caffeine-free.",
  "स्लिम टी: 6 जड़ी-बूटियों वाली कैफीन-फ्री हर्बल चाय।",
  "Aap din mein kitne cup chai peete ho? Comment karo 👇", "SLIM", "Us chai-premi dost ko bhejo jo 'thodi si' kehta hai",
  ["#slimtea", "#herbaltea", "#chailover", "#healthtipshindi", "#ayurveda"],
  "Din mein 5 cup cheeni wali chai, aur har baar yahi: \"thodi si hai.\" Chai chhodna mushkil tha, to sawal badla: chai ko hi halka bana len to?\n\nSlim Tea mein 6 herbs hain: hibiscus, saunf, dalchini, haldi, mulethi aur adrak. 1 chammach garam paani mein daaliye, chhaniye, aur chuski lijiye. Caffeine-free.",
  "Ek aadmi apni chai ki aadat ke baare mein batata hai, phir Slim Tea ki 6 jadi-bootiyan aur banane ka tarika dikhaya jaata hai."),
 "u02b_slimtea_skeptic": ("Dec 2", "Slim Tea",
  "Slim Tea peene se weight apne aap ghat jaata hai? 🤔 Sach ye hai",
  "Koi bhi chai akele weight nahi ghatati. Slim Tea 6 herbs wali caffeine-free chai hai, cheeni wali chai ki jagah ek behtar aadat.",
  "स्लिम टी: 6 जड़ी-बूटियों वाली हल्की चाय, चीनी वाली चाय की जगह बेहतर आदत।",
  "Aap chai mein cheeni kitni lete ho? Comment karo 👇", "SLIM", "Us dost ko bhejo jo kehta hai 'chai se weight ghat jaata hai'",
  ["#slimtea", "#herbaltea", "#chailover", "#healthtipshindi", "#ayurveda"],
  "\"Slim Tea peene se weight apne aap ghat jaata hai, hai na?\" Nahi. Koi bhi chai akele weight nahi ghatati.\n\nSlim Tea 6 herbs wali halki, caffeine-free chai hai. Cheeni wali chai ki jagah ek behtar aadat, jo balanced khane aur roz ki sair ke saath routine ka hissa banti hai.",
  "Do log baat karte hain: ek poochti hai kya Slim Tea se weight apne aap ghat jaata hai, doosra saaf batata hai ki koi chai akele weight nahi ghatati."),
 "u03a_tulsi_confess": ("Dec 3", "Tulsi Drops",
  "Dadi roz subah tulsi chabane ko kehti thi, aur main hansti thi 🌿",
  "Tulsi Drops: 5 tulsi ki kisme (shyam, ram, van, arjak, kapoor). Pack ke hisaab se bade 4 boond, bachche 2 boond, paani mein, din mein 2 baar.",
  "तुलसी ड्रॉप्स: श्याम, राम, वन, अर्जक और कपूर, 5 तरह की तुलसी।",
  "Aapke ghar mein tulsi ki aadat kaun nibhata hai? Comment karo 👇", "TULSI", "Us dost ko bhejo jiski dadi tulsi ki baat karti thi",
  ["#tulsidrops", "#tulsi", "#dadikenuskhe", "#healthtipshindi", "#ayurveda"],
  "Dadi roz subah tulsi chabane ko kehti thi, aur hum hans dete the. Ab samajh aaya, wo aadat yun hi nahi thi.\n\nPar aaj patte laana, todna, dhona, itna time kiske paas hai? Tulsi Drops mein tulsi ki 5 kisme hain: shyam, ram, van, arjak aur kapoor. Pack ke hisaab se bade 4 boond, bachche 2 boond, paani mein, din mein 2 baar.",
  "Ek mahila dadi ki tulsi wali aadat yaad karti hai, phir Tulsi Drops ki 5 kisme aur lene ka tarika dikhaya jaata hai."),
 "u03b_tulsi_skeptic": ("Dec 3", "Tulsi Drops",
  "Tulsi ki boondein? Patte kha lo, kya zaroorat hai! 🌿 Dono ki baat",
  "Tulsi Drops 5 tarah ki tulsi (shyam, ram, van, arjak, kapoor) ka suvidhajanak roop hai. Bade 4 boond, din mein 2 baar, pack ke hisaab se.",
  "तुलसी ड्रॉप्स: पाँच तरह की तुलसी का सुविधाजनक रूप।",
  "Aap subah tulsi lete ho? Comment karo 👇", "TULSI", "Us dost ko bhejo jo kehta hai 'patte kaafi hain'",
  ["#tulsidrops", "#tulsi", "#dadikenuskhe", "#healthtipshindi", "#ayurveda"],
  "\"Tulsi ki boondein? Patte kha lo, kya zaroorat hai!\" Patte bahut achhe hain. Par roz taaze milna aur har kism milna aasan nahi.\n\nTulsi Drops 5 tarah ki tulsi ka suvidhajanak roop hai: paani mein daaliye aur pee lijiye. Bade 4 boond, din mein 2 baar, pack ke hisaab se. Patte bhi achhe, suvidha ke liye boondein bhi.",
  "Do log baat karte hain: ek kehta hai tulsi ke patte hi kaafi hain, doosri Tulsi Drops ki suvidha aur lene ka tarika batati hai."),
 "u04a_berry_confess": ("Dec 4", "Berry Wellness Drink",
  "Subah uthte hi pehli cheez chai? Mera bhi yahi haal tha ☕",
  "Berry Wellness Drink: acai, blueberry, goji, elderberry, aloe aur shahad. 30 ml paani mein, subah khaali pet.",
  "बेरी वेलनेस ड्रिंक: एकाई, ब्लूबेरी, गोजी, एल्डरबेरी, एलोवेरा और शहद।",
  "Aap subah sabse pehle kya lete ho? Comment karo 👇", "BERRY", "Us dost ko bhejo jo subah bina chai ke uthta hi nahi",
  ["#berrydrink", "#morningroutine", "#wellnessdrink", "#healthtipshindi", "#ayurveda"],
  "Subah uthte hi meri pehli cheez thi chai, aur kuch nahi. Din ki shuruaat mein body ko kya de raha hoon, ye maine kabhi socha hi nahi.\n\nBerry Wellness Drink mein acai, blueberry, goji, elderberry, aloe aur shahad hai. 30 ml paani mein milaiye, subah khaali pet. Routine ka hissa, dawai nahi.",
  "Ek aadmi apni subah ki chai ki aadat batata hai, phir Berry Wellness Drink ke ingredients aur 30 ml paani mein milane ka tarika dikhaya jaata hai."),
 "u04b_berry_skeptic": ("Dec 4", "Berry Wellness Drink",
  "Saare drinks ek jaise hote hain? Label padho 🏷️",
  "Berry Wellness Drink label: acai, blueberry, goji, elderberry. 30 ml paani mein, subah khaali pet. Wellness drink hai, dawai nahi.",
  "बेरी वेलनेस ड्रिंक: लेबल पढ़ें, 30 मिली पानी में, सुबह खाली पेट।",
  "Aap subah kya peete ho? Comment karo 👇", "BERRY", "Us dost ko bhejo jo kehta hai 'saare drinks ek jaise hain'",
  ["#berrydrink", "#morningroutine", "#wellnessdrink", "#healthtipshindi", "#ayurveda"],
  "\"Drink to sab ek jaise hote hain, hai na?\" Label padhna shuru kijiye.\n\nBerry Wellness Drink mein acai, blueberry, goji aur elderberry hai. 30 ml paani mein, subah khaali pet. Ye wellness drink hai, dawai nahi. Asar sabka alag hota hai; roz ki routine hi asli cheez hai.",
  "Do log baat karte hain: ek kehti hai saare drinks ek jaise hain, doosra label padhkar Berry Wellness Drink ke ingredients aur tarika batata hai."),
 "u05a_protein_confess": ("Dec 5", "Protein Powder",
  "Thaali mein roti-chawal poora, par protein? Kabhi ginna hi nahi 🤔",
  "Teamex Protein Powder: chocolate flavour, 35% protein, sugar-free. Gunguna paani ya doodh mein, label ke hisaab se.",
  "टीमएक्स प्रोटीन पाउडर: चॉकलेट फ़्लेवर, 35% प्रोटीन, शुगर-फ़्री।",
  "Aap roz kitna protein lete ho? Pata nahi? Comment karo 👇", "PROTEIN", "Us dost ko bhejo jo protein sirf gym walon ka maanta hai",
  ["#proteinpowder", "#proteinindia", "#healthyeating", "#healthtipshindi", "#ayurveda"],
  "Meri thaali mein roti-chawal poora tha, par protein? Kabhi ginna hi nahi. Aur laga ki protein to bas gym walon ka mamla hai.\n\nDal, paneer, doodh achhe sources hain, par roz ki zaroorat poori karna kabhi mushkil hota hai. Teamex Protein Powder: chocolate flavour, 35% protein, sugar-free. Gunguna paani ya doodh mein label ke hisaab se daaliye aur achhe se shake kijiye.",
  "Ek mahila apni thaali mein protein ki kami ke baare mein sochti hai, phir Teamex Protein Powder ke chocolate flavour aur banane ka tarika dikhaya jaata hai."),
 "u05b_protein_skeptic": ("Dec 5", "Protein Powder",
  "Protein powder sirf gym walon ke liye? Aisa zaroori nahi 💪",
  "Teamex Protein Powder: chocolate, 35% protein, sugar-free. Powder madad ke liye hai, khane ki jagah nahi.",
  "टीमएक्स प्रोटीन पाउडर: चॉकलेट, 35% प्रोटीन, शुगर-फ़्री। खाने की जगह नहीं।",
  "Aap kya sochte ho? Comment karo 👇", "PROTEIN", "Us dost ko bhejo jo kehta hai 'protein powder sirf gym walon ka'",
  ["#proteinpowder", "#proteinindia", "#healthyeating", "#healthtipshindi", "#ayurveda"],
  "\"Protein powder to sirf gym wale lete hain, humein kya!\" Zaroori nahi. Protein har kisi ke roz ke khane ka hissa hai.\n\nDal-paneer achhe hain, par roz poora karna aasan nahi. Powder madad ke liye hai, khane ki jagah nahi. Teamex Protein Powder: chocolate, 35% protein, sugar-free.",
  "Do log baat karte hain: ek kehta hai protein powder sirf gym walon ke liye hai, doosri samjhati hai ki protein roz ke khane ka hissa hai."),
 "u06a_spirulina_confess": ("Dec 6", "Spirulina",
  "Hafte mein ek baar salad = hara poshan poora? 🥗😅",
  "Teamex Spirulina Tablet (60 tablet): hari shaival ka supplement. Label ke hisaab se 2 tablet naashte ke saath, 2 dinner ke saath.",
  "टीमएक्स स्पिरुलिना टैबलेट: हरी शैवाल का सप्लीमेंट, 60 टैबलेट का पैक।",
  "Aapki thaali mein hara kitna hai? Comment karo 👇", "SPIRU", "Us dost ko bhejo jo hafte mein ek baar salad khaata hai",
  ["#spirulina", "#greennutrition", "#healthyeating", "#healthtipshindi", "#ayurveda"],
  "Hafte mein ek baar salad khaakar main sochta tha, hara poshan poora! Sach ye hai ki roz ki thaali mein harapan aksar kam pad jaata hai, aur bhaagdaud mein salad kaatne ka time kiske paas hai?\n\nSpirulina ek hari shaival hai aur ye tablet roop mein aati hai. Label ke hisaab se 2 tablet naashte ke saath, 2 dinner ke saath.",
  "Ek aadmi apni thaali mein hare poshan ki kami ke baare mein sochta hai, phir Spirulina tablet ka pack aur lene ka tarika dikhaya jaata hai."),
 "u06b_spirulina_skeptic": ("Dec 6", "Spirulina",
  "Spirulina? Ye to Instagram walon ka naya fashion hai! 🌿 Sach kya hai",
  "Teamex Spirulina Tablet, 60 tablet ka pack. Ye supplement hai, sabziyon ki jagah nahi. Label ke hisaab se naashte aur dinner ke saath.",
  "स्पिरुलिना: एक हरी शैवाल का सप्लीमेंट, सब्ज़ियों की जगह नहीं।",
  "Aap supplement lete ho? Comment karo 👇", "SPIRU", "Us dost ko bhejo jo kehta hai 'ye to bas fashion hai'",
  ["#spirulina", "#greennutrition", "#healthyeating", "#healthtipshindi", "#ayurveda"],
  "\"Spirulina? Ye to Instagram walon ka naya fashion hai!\" Fashion nahi, par jaadu bhi nahi. Ye ek hari shaival hai jiska supplement banta hai.\n\nTeamex Spirulina Tablet, 60 tablet ka pack. Ye supplement hai, khane ki jagah nahi. Label ke hisaab se naashte aur dinner ke saath.",
  "Do log baat karte hain: ek kehti hai spirulina bas fashion hai, doosra samjhata hai ki ye ek supplement hai aur sabziyon ki jagah nahi."),
 "u07a_seabuck_confess": ("Dec 7", "Sea Buckthorn Drink",
  "Sardi aa gayi, aur meri immunity routine? 'Kal se shuru!' 🧣😅",
  "Sea Buckthorn Wellness Drink: Himalayan sea buckthorn, haldi, ashwagandha, giloy, shatavari. No added sugar. 30 ml drink + 30 ml gunguna paani, subah ya shaam.",
  "सी बकथॉर्न वेलनेस ड्रिंक: हिमालयन सी बकथॉर्न, हल्दी, अश्वगंधा, गिलोय, शतावरी।",
  "Aapki sardi ki routine kya hai? Comment karo 👇", "SEA", "Us dost ko bhejo jo 'kal se' ka waada karta hai",
  ["#seabuckthorn", "#wintercare", "#wellnessdrink", "#healthtipshindi", "#ayurveda"],
  "Sardi aa gayi, aur meri routine? \"Kal se shuru!\" Wo kal kabhi aata hi nahi. Kaadha banana, chhanna, roz subah, sach mein mehnat lagti hai.\n\nSea Buckthorn Wellness Drink mein Himalayan sea buckthorn, haldi, ashwagandha, giloy aur shatavari hai, chini alag se nahi. 30 ml drink aur 30 ml gunguna paani, subah ya shaam.",
  "Ek mahila sardi ki routine 'kal se' taalne ki baat karti hai, phir Sea Buckthorn Wellness Drink ke ingredients aur banane ka tarika dikhaya jaata hai."),
 "u07b_seabuck_skeptic": ("Dec 7", "Sea Buckthorn Drink",
  "Immunity wali saari cheezein ek jaisi? Bas naam alag? 🧐",
  "Koi drink bimari nahi rokta. Sea Buckthorn Wellness Drink roz ki routine ko support karta hai: Himalayan sea buckthorn, haldi, ashwagandha, giloy, shatavari, no added sugar.",
  "सी बकथॉर्न वेलनेस ड्रिंक: रोज़ की रूटीन को सपोर्ट, चीनी अलग से नहीं।",
  "Aap kya lete ho sardi mein? Comment karo 👇", "SEA", "Us dost ko bhejo jo kehta hai 'sab immunity drinks ek jaise'",
  ["#seabuckthorn", "#wintercare", "#wellnessdrink", "#healthtipshindi", "#ayurveda"],
  "\"Immunity wali saari cheezein ek jaisi hain, bas naam alag!\" Pehle ek sach: koi drink bimari nahi rokta. Ye bas roz ki routine ko support karta hai.\n\nSea Buckthorn Wellness Drink mein Himalayan sea buckthorn, haldi, ashwagandha, giloy aur shatavari hai, chini alag se nahi. 30 ml drink aur 30 ml gunguna paani, subah ya shaam.",
  "Do log baat karte hain: ek kehta hai saari immunity cheezein ek jaisi hain, doosri saaf batati hai ki koi drink bimari nahi rokta aur label ke ingredients dikhati hai."),
}

def ig(n):
    d = D[n]; (_, _, hook, kw, deva, q, KW, send, tags, _, _) = d
    return "\n".join([hook, "", kw, deva, "", f"💬 {q}", f"👉 Details ke liye comment mein {KW} likhiye ya WhatsApp {WA}",
                      f"📤 {send}", "🔖 Save kar lijiye", "➕ Roz ek nayi desi aadat ke liye follow: @ayurvision_02", "",
                      PROD, AI, "", " ".join(tags)])

def fb(n):
    d = D[n]; (_, prod, hook, _, deva, q, KW, send, tags, story, _) = d
    return "\n".join([hook, "", story, "", deva, "", f"💬 {q}", f"👉 Details ke liye comment mein {KW} likhiye ya WhatsApp karein: {WA}",
                      f"📤 {send}", "", "(Sound off? Koi baat nahi, poori baat screen par likhi hai.)", "", PROD, AI, "", " ".join(tags[:4])])

def first_comment(n):
    d = D[n]; KW = d[6]
    return f"{d[5]}\n\n{KW} likhiye, hum DM mein poori jaankari bhej denge. Ya WhatsApp: {WA}\n\n{PROD}"

out = {}
for n in D:
    out[n] = dict(day=D[n][0], product=D[n][1], keyword=D[n][6], ig=ig(n), fb=fb(n), first_comment=first_comment(n), alt=D[n][10])
    assert len(D[n][8]) == 5
    assert len(D[n][2]) <= 125, (n, len(D[n][2]))
json.dump(out, open("queue/captions_u.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(out), "captions written")
