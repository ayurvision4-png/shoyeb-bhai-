# -*- coding: utf-8 -*-
"""Captions for batch-2 UGC reels (u08a..u12b): D3 / B12 / Calcium / Shilajit / Red Aloe Vera. Facts only from the product slides + pdf3. No prices, no cure/result claims."""
import json
PROD = "Yeh ek wellness product hai, dawai nahi. Results alag-alag ho sakte hain. Apne doctor ki salah zaroor lein."
AI = "🤖 Is video ki voice aur visuals AI/stock footage se bane hain."
WA = "7596985205"
# name: (day, product, hook, kw, deva, question, KW, send, tags, fb_story, alt)
D = {
 "u08a_d3_confess": ("Dec 26", "D3 Daily Oral Spray",
  "Subah 9 se raat 9 tak andar, aur dhoop? Kabhi ginti hi nahi 🌤️",
  "Teamex D3 Daily Oral Spray: sunshine vitamin, ek spray mein. Bottle hilao, seedha muh mein spray. 24 ghante mein 4 spray se zyada nahi.",
  "टीमएक्स डी3 डेली ओरल स्प्रे: सनशाइन विटामिन, एक स्प्रे में।",
  "Aap din mein kitni dhoop lete ho? Comment karo 👇", "D3", "Us dost ko bhejo jo din bhar office mein rehta hai",
  ["#vitamind3", "#oralspray", "#sunshinevitamin", "#healthtipshindi", "#wellness"],
  "Office, ghar, gaadi, phir ghar. Subah 9 se raat 9 tak andar, aur dhoop ke liye time hi nahi bachta. Bahar niklo bhi to shaam ho chuki hoti hai.\n\nTeamex D3 Daily Oral Spray: sunshine vitamin, ek spray mein. Bottle hilaiye, seedha muh mein spray kijiye. 24 ghante mein 4 spray se zyada nahi. Ye supplement hai, dhoop ki jagah nahi.",
  "Ek mahila apni office-ghar ki routine mein dhoop na milne ki baat karti hai, phir D3 Daily Oral Spray aur use karne ka tarika dikhaya jaata hai."),
 "u08b_d3_skeptic": ("Dec 26", "D3 Daily Oral Spray",
  "Spray wala vitamin? Goli hi theek hai, ye naya fashion kya hai 🤔",
  "Teamex D3 Daily Oral Spray, blueberry flavour. Bottle hilao, muh mein spray. 24 ghante mein 4 spray se zyada nahi. Supplement hai, dhoop ki jagah nahi.",
  "टीमएक्स डी3 डेली ओरल स्प्रे: ब्लूबेरी फ़्लेवर, सीधे मुँह में स्प्रे।",
  "Aap kya lete ho, goli ya spray? Comment karo 👇", "D3", "Us dost ko bhejo jo kehta hai 'goli hi theek hai'",
  ["#vitamind3", "#oralspray", "#sunshinevitamin", "#healthtipshindi", "#wellness"],
  "\"Spray wala vitamin? Goli hi theek hai, ye kya naya fashion hai!\" Goli nigalna har kisi ko pasand nahi, isliye spray ka option bhi hai.\n\nTeamex D3 Daily Oral Spray blueberry flavour mein aata hai. Bottle hilaiye aur seedha muh mein spray kijiye, 24 ghante mein 4 spray se zyada nahi. Ye supplement hai, dhoop ki jagah nahi.",
  "Do log baat karte hain: ek spray wale vitamin par shak karta hai, doosri blueberry flavour wale D3 spray ka tarika aur savdhaani batati hai."),
 "u09a_b12_confess": ("Dec 27", "B12 Daily Oral Spray",
  "Goli nigalna pasand nahi, isliye supplement hamesha chhoot jaata tha 💊😅",
  "Teamex B12 Daily Oral Spray: goli nahi, bas spray. Bottle hilao, muh mein spray. 24 ghante mein 4 spray se zyada nahi.",
  "टीमएक्स बी12 डेली ओरल स्प्रे: गोली नहीं, बस स्प्रे।",
  "Aap supplement kaise lete ho, goli ya spray? Comment karo 👇", "B12", "Us dost ko bhejo jo goli nigalne se bachta hai",
  ["#vitaminb12", "#oralspray", "#dailyroutine", "#healthtipshindi", "#wellness"],
  "Goliyan nigalna mujhe kabhi pasand nahi aaya, aur isiliye supplement hamesha chhoot jaate the. Dabba khula reh jaata, goli paani ke bina atakti, aur routine hi chhoot jaata.\n\nBhagdaud wale din mein wahi routine tikta hai jo aasan ho. Teamex B12 Daily Oral Spray: goli nahi, bas spray. Bottle hilaiye, seedha muh mein spray kijiye, 24 ghante mein 4 spray se zyada nahi.",
  "Ek aadmi goli nigalne ki pareshani batata hai, phir B12 Daily Oral Spray aur use karne ka tarika dikhaya jaata hai."),
 "u09b_b12_skeptic": ("Dec 27", "B12 Daily Oral Spray",
  "Spray se vitamin? Ye to sirf marketing ka naya tareeka hai! 🤨",
  "Teamex B12 Daily Oral Spray, strawberry flavour. Bottle hilao, muh mein spray, 24 ghante mein 4 spray tak. Supplement hai, dawai nahi.",
  "टीमएक्स बी12 डेली ओरल स्प्रे: स्ट्रॉबेरी फ़्लेवर।",
  "Aap kya sochte ho, sirf marketing ya suvidha? Comment karo 👇", "B12", "Us dost ko bhejo jo kehta hai 'ye sab marketing hai'",
  ["#vitaminb12", "#oralspray", "#dailyroutine", "#healthtipshindi", "#wellness"],
  "\"Spray se vitamin? Ye to sirf marketing ka naya tareeka hai!\" Tareeka naya hai, par baat seedhi hai: kuch logon ko goli nigalna pasand nahi.\n\nTeamex B12 Daily Oral Spray strawberry flavour mein hai. Bottle hilaiye, muh mein spray kijiye, 24 ghante mein 4 spray tak. Ye supplement hai, dawai nahi. Balanced khana zaroori hai, aur asar sabka alag hota hai.",
  "Do log baat karte hain: ek B12 spray ko marketing kehti hai, doosra strawberry flavour wale spray ka tarika aur savdhaani batata hai."),
 "u10a_calcium_confess": ("Dec 28", "Calcium Chewable",
  "Calcium to bas badon ki baat hai, mujhe kya zaroorat? Maine bhi yahi socha tha 🦴",
  "Teamex Calcium Chewable: calcium citrate, vitamin D3, magnesium, zinc. Pani ki zaroorat nahi, bas chabaiye. Label ke hisaab se din mein 2 tablet. Mango-vanilla swaad.",
  "टीमएक्स कैल्शियम च्यूएबल: कैल्शियम सिट्रेट, विटामिन डी3, मैग्नीशियम और ज़िंक।",
  "Aapke ghar mein roz doodh kaun peeta hai? Comment karo 👇", "CALCIUM", "Us dost ko bhejo jiska doodh-dahi aksar chhoot jaata hai",
  ["#calcium", "#chewabletablet", "#dailyroutine", "#healthtipshindi", "#wellness"],
  "Main sochti thi, calcium to bas badon ki baat hai. Label ke hisaab se calcium mazboot haddiyon aur daanton ke liye zaroori hai, aur bhagdaud mein doodh-dahi bhi kai baar chhoot jaate hain.\n\nTeamex Calcium Chewable mein calcium citrate, vitamin D3, magnesium aur zinc hai. Pani ki zaroorat nahi, bas chabaiye. Label ke hisaab se din mein 2 tablet, mango-vanilla swaad mein.",
  "Ek mahila calcium ke baare mein apni purani soch batati hai, phir Calcium Chewable ke ingredients aur lene ka tarika dikhaya jaata hai."),
 "u10b_calcium_skeptic": ("Dec 28", "Calcium Chewable",
  "Kya calcium ki ek goli se haddiyan mazboot ho jaati hain? 🦴🤔",
  "Ek goli se jaadu nahi. Khana, dhoop aur kasrat teeno maayne rakhte hain. Teamex Calcium Chewable: calcium citrate, vitamin D3, magnesium, zinc. Label ke hisaab se din mein 2.",
  "टीमएक्स कैल्शियम च्यूएबल: कैल्शियम सिट्रेट, विटामिन डी3, मैग्नीशियम और ज़िंक।",
  "Khana, dhoop ya kasrat, aap kis mein pakke ho? Comment karo 👇", "CALCIUM", "Us dost ko bhejo jo kehta hai 'ek goli kaafi hai'",
  ["#calcium", "#chewabletablet", "#dailyroutine", "#healthtipshindi", "#wellness"],
  "\"Kya calcium ki ek goli se haddiyan mazboot ho jaati hain?\" Nahi, ek goli se jaadu nahi hota. Haddiyon ke liye khana, dhoop aur kasrat, teeno maayne rakhte hain.\n\nTablet ka kaam hai roz ki zaroorat mein support. Teamex Calcium Chewable mein calcium citrate, vitamin D3, magnesium aur zinc hai. Chabane wali tablet hai, pani nahi chahiye, label ke hisaab se din mein 2.",
  "Do log baat karte hain: ek poochta hai kya ek calcium goli se haddiyan mazboot ho jaati hain, doosri saaf batati hai ki khana, dhoop aur kasrat bhi zaroori hain."),
 "u11a_shilajit_confess": ("Dec 29", "Shilajit Gummy",
  "Shilajit = kadwa, chipchipa, peena mushkil? Maine bhi yahi socha tha 😅",
  "Teamex Shilajit Gummy: shilajit, kali musli, ashwagandha aur imli. Label ke hisaab se khane ke baad 1 gummy, din mein 2 baar.",
  "टीमएक्स शिलाजीत गमी: शिलाजीत, काली मूसली, अश्वगंधा और इमली।",
  "Aapne shilajit kabhi aazmaya hai? Comment karo 👇", "SHILAJIT", "Us dost ko bhejo jo shilajit se door bhaagta hai",
  ["#shilajit", "#gummies", "#ayurveda", "#healthtipshindi", "#wellness"],
  "Maine socha tha shilajit to kadwa, chipchipa aur peena mushkil hota hai, isliye kabhi shuru hi nahi kiya. Purani soch thi. Phir pata chala ki ab ye gummy ke roop mein bhi aata hai.\n\nTeamex Shilajit Gummy: shilajit, kali musli, ashwagandha aur imli. Label ke hisaab se khane ke baad 1 gummy, din mein 2 baar. Bataayi gayi matra se zyada nahi.",
  "Ek aadmi shilajit ke kadwe swaad ki purani soch batata hai, phir Shilajit Gummy ke ingredients aur lene ka tarika dikhaya jaata hai."),
 "u11b_shilajit_skeptic": ("Dec 29", "Shilajit Gummy",
  "Shilajit to bas purane zamane ki cheez hai, hai na? 🤔",
  "Teamex Shilajit Gummy: shilajit, kali musli, ashwagandha, imli. Doodh, nuts, moongfali aur soya alag se nahi daale gaye. Khane ke baad 1 gummy, din mein 2 baar.",
  "टीमएक्स शिलाजीत गमी: इमली के स्वाद में, गमी के रूप में।",
  "Aap kya sochte ho, purani cheez ya naya roop? Comment karo 👇", "SHILAJIT", "Us dost ko bhejo jo kehta hai 'ye to purani cheez hai'",
  ["#shilajit", "#gummies", "#ayurveda", "#healthtipshindi", "#wellness"],
  "\"Shilajit to bas purane zamane ki cheez hai, hai na?\" Purana zaroor hai, par ab naye roop mein, gummy mein, imli ke swaad ke saath.\n\nTeamex Shilajit Gummy mein shilajit, kali musli, ashwagandha aur imli hai. Doodh, nuts, moongfali aur soya alag se nahi daale gaye. Khane ke baad 1 gummy, din mein 2 baar. Ye supplement hai, dawai nahi.",
  "Do log baat karte hain: ek shilajit ko purane zamane ki cheez kehti hai, doosra gummy ke ingredients aur lene ka tarika batata hai."),
 "u12a_aloe_confess": ("Dec 30", "Red Aloe Vera Drink",
  "Ghar mein aloe vera ka paudha tha, aur main bas dekhti rehti thi 🪴",
  "Teamex Red Aloe Vera Drink: aloe vera juice, guava juice aur vitamin C. Bade 30 ml, din mein 2 baar, ek glass paani ke saath, khane se pehle. Bachche 15 ml.",
  "टीमएक्स रेड एलोवेरा ड्रिंक: एलोवेरा जूस, ग्वावा जूस और विटामिन सी।",
  "Aapke ghar ka aloe paudha ab kahan hai? Comment karo 👇", "ALOE", "Us dost ko bhejo jiske ghar mein aloe paudha sirf dekhne ke liye hai",
  ["#aloevera", "#wellnessdrink", "#guava", "#healthtipshindi", "#wellness"],
  "Mere ghar mein aloe vera ka paudha tha, aur main bas use dekhti rehti thi. Gel nikaalna, chhanna, peena, itni mehnat roz kaun kare? Isliye wo paudha bas dikhave ka reh gaya.\n\nTeamex Red Aloe Vera Drink mein aloe vera juice, guava juice aur vitamin C hai. Bade 30 ml, din mein 2 baar, ek glass paani ke saath, khane se pehle. Bachche 15 ml.",
  "Ek mahila apne ghar ke aloe paudhe ki baat karti hai, phir Red Aloe Vera Drink ke ingredients aur peene ka tarika dikhaya jaata hai."),
 "u12b_aloe_skeptic": ("Dec 30", "Red Aloe Vera Drink",
  "Laal aloe vera? Aloe to hara hota hai, ye kya naya natak! 🤨",
  "Teamex Red Aloe Vera Wellness Drink: aloe vera juice, guava juice, vitamin C. Bade 30 ml, din mein 2 baar, paani ke saath, khane se pehle. Wellness drink hai, dawai nahi.",
  "टीमएक्स रेड एलोवेरा वेलनेस ड्रिंक: एलोवेरा जूस, ग्वावा जूस और विटामिन सी।",
  "Aap kya sochte ho, naya natak ya naya option? Comment karo 👇", "ALOE", "Us dost ko bhejo jo kehta hai 'aloe to hara hota hai'",
  ["#aloevera", "#wellnessdrink", "#guava", "#healthtipshindi", "#wellness"],
  "\"Laal aloe vera? Aloe to hara hota hai, ye kya naya natak!\" Label par saaf likha hai: aloe vera juice, guava juice aur vitamin C.\n\nTeamex Red Aloe Vera Wellness Drink: bade 30 ml, din mein 2 baar, ek glass paani ke saath, khane se pehle. Bachchon ke liye 15 ml. Ye wellness drink hai, dawai nahi.",
  "Do log baat karte hain: ek laal aloe vera par shak karta hai, doosri label ke ingredients aur peene ka tarika batati hai."),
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
    assert len(D[n][8]) == 5; assert len(D[n][2]) <= 125, (n, len(D[n][2]))
json.dump(out, open("queue/captions_u2.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(out), "captions written")
