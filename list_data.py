# -*- coding: utf-8 -*-
# Save-worthy "desi checklist" reels (Dec 27 viral fix). General wellness habits only: no product claims, no disease / cure / weight-loss promises.
CTA_SAY = "सेव कर लो, दोस्त को भेजो। फ़्री सात दिन का चार्ट चाहिए? कमेंट में चार्ट लिखो।"
CTA_TXT = "*Save kar lo, dost ko *bhejo. Free *7 din ka chart chahiye? Comment mein *CHART likho."
DISC = "Yeh general wellness tips hain, medical advice nahi."
# key, voice, title line1, title line2, items(5, Hinglish), say0, txt0, say1, txt1, say2, txt2
LISTS = [
 ("l01_meal", "f", "KHANE KE BAAD", "5 DESI AADATEIN",
  ["10 minute dheere tehlo", "Turant letna nahi", "Ek chammach saunf", "Paani dheere-dheere piyo", "2 minute gehri saans"],
  "खाने के बाद की पाँच देसी आदतें। सेव कर लो!", "*Khane ke baad ki *5 desi aadatein. *Save kar lo!",
  "एक, दस मिनट धीरे टहलिए। दो, खाते ही लेटिए मत। तीन, एक चम्मच सौंफ।", "*Ek, 10 minute dheere *tehlo. *Do, khate hi *letna mat. *Teen, ek chammach *saunf.",
  "चार, पानी धीरे-धीरे पीजिए। पाँच, दो मिनट गहरी साँस लीजिए।", "*Chaar, paani *dheere dheere piyo. *Paanch, 2 minute *gehri saans lo."),
 ("l02_morning", "m", "SUBAH UTHTE HI", "5 SMART AADATEIN",
  ["Phone se pehle paani", "2 minute stretching", "Khidki kholo, taazi hawa", "Naashta skip mat karo", "Aaj ka ek goal likho"],
  "सुबह उठते ही पाँच स्मार्ट आदतें। सेव कर लो!", "*Subah uthte hi *5 smart aadatein. *Save kar lo!",
  "एक, फ़ोन से पहले एक गिलास पानी। दो, दो मिनट स्ट्रेचिंग। तीन, खिड़की खोलिए, ताज़ी हवा लीजिए।", "*Ek, phone se pehle *paani. *Do, 2 minute *stretching. *Teen, khidki kholo, *taazi hawa.",
  "चार, नाश्ता मत छोड़िए। पाँच, आज का एक छोटा गोल लिख लीजिए।", "*Chaar, naashta *skip mat karo. *Paanch, aaj ka ek *goal likho."),
 ("l03_night", "f", "SONE SE PEHLE", "5 AADATEIN",
  ["Phone 30 minute pehle band", "Halka, jaldi khana", "Kal ki list likh lo", "Kamre ki light dim karo", "10 baar gehri saans"],
  "सोने से पहले की पाँच आदतें। सेव कर लो!", "*Sone se pehle ki *5 aadatein. *Save kar lo!",
  "एक, फ़ोन तीस मिनट पहले बंद। दो, हल्का और जल्दी खाना। तीन, कल की लिस्ट लिख लीजिए।", "*Ek, phone *30 minute pehle band. *Do, halka aur *jaldi khana. *Teen, kal ki *list likho.",
  "चार, कमरे की लाइट धीमी कीजिए। पाँच, दस बार गहरी साँस लीजिए।", "*Chaar, kamre ki *light dim karo. *Paanch, 10 baar *gehri saans."),
 ("l04_chai", "m", "CHAI PEENE WALE", "5 SMART SWAP", 
  ["Cheeni ek chammach kam", "Adrak ya tulsi daalo", "Chai se pehle paani", "Din mein 2 cup tak", "Biscuit ki jagah makhana"],
  "चाय पीने वालों के लिए पाँच स्मार्ट बदलाव। सेव कर लो!", "*Chai peene walon ke liye *5 smart swap. *Save kar lo!",
  "एक, चीनी एक चम्मच कम। दो, अदरक या तुलसी डालिए। तीन, चाय से पहले एक गिलास पानी।", "*Ek, cheeni ek chammach *kam. *Do, adrak ya *tulsi daalo. *Teen, chai se pehle *paani.",
  "चार, दिन में दो कप तक रखिए। पाँच, बिस्किट की जगह मखाना लीजिए।", "*Chaar, din mein *2 cup tak. *Paanch, biscuit ki jagah *makhana."),
 ("l05_desk", "f", "DESK JOB WALON KE", "5 MINI BREAKS",
  ["Har ghante khade ho", "Gardan dheere ghumao", "Kandhe upar-neeche", "20 second door dekho", "Paani bottle saamne rakho"],
  "डेस्क जॉब वालों के लिए पाँच मिनी ब्रेक। सेव कर लो!", "*Desk job walon ke liye *5 mini break. *Save kar lo!",
  "एक, हर घंटे खड़े हो जाइए। दो, गर्दन धीरे घुमाइए। तीन, कंधे ऊपर-नीचे कीजिए।", "*Ek, har ghante *khade ho. *Do, gardan *dheere ghumao. *Teen, kandhe *upar-neeche.",
  "चार, बीस सेकंड दूर देखिए। पाँच, पानी की बोतल सामने रखिए।", "*Chaar, *20 second door dekho. *Paanch, paani ki *bottle saamne rakho."),
 ("l06_dadi", "m", "DADI-NANI KI", "5 AADATEIN", 
  ["Zameen pe baith ke khana", "Dhyaan se, chaba ke khana", "Subah jaldi uthna", "Ghar ka, mausami khana", "Shaam ko thoda tehelna"],
  "दादी-नानी की पाँच आदतें, जो हम भूल गए। सेव कर लो!", "*Dadi-nani ki *5 aadatein, jo hum *bhool gaye. *Save kar lo!",
  "एक, ज़मीन पर बैठकर खाना। दो, ध्यान से, चबाकर खाना। तीन, सुबह जल्दी उठना।", "*Ek, zameen pe baith ke *khana. *Do, dhyaan se *chaba ke. *Teen, subah *jaldi uthna.",
  "चार, घर का मौसमी खाना। पाँच, शाम को थोड़ा टहलना।", "*Chaar, ghar ka *mausami khana. *Paanch, shaam ko thoda *tehelna."),
]
