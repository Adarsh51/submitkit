# SubmitKit (हिंदी गाइड)

[Read in English](README.md)

**टीम सबमिशन जमा करने से पहले गलत फ़ाइल नाम, डुप्लिकेट वर्ज़न और छूटे हुए विषयों को पकड़ें।**

SubmitKit एक ज़ीरो-डिपेंडेंसी Python CLI टूल है जो छात्र टीमों के सबमिशन फ़ोल्डर की जाँच करता है। यह नामकरण नियम (naming convention), खाली या डुप्लिकेट फ़ाइलें और ज़रूरी विषयों (required subjects) की जाँच करता है, और एक सबमिशन मेनिफ़ेस्ट (`manifest.md` / `manifest.json`) भी बनाता है।

## जल्दी शुरुआत करें (Quick Start)

सबसे पहले रिपॉज़िटरी क्लोन करें और उदाहरण फ़ोल्डर पर टूल चलाएँ:

```bash
git clone https://github.com/Adarsh51/submitkit.git
cd submitkit
python submitkit.py check examples/sample-submissions
```

अपने सबमिशन फ़ोल्डर की जाँच करने और मेनिफ़ेस्ट बनाने के लिए:

```bash
python submitkit.py check path/to/submissions --manifest
```

अपने कॉलेज या टीम के हिसाब से नियम बनाने के लिए (`submitkit.json` फ़ाइल बनेगी जिसे आप एडिट कर सकते हैं):

```bash
python submitkit.py init path/to/submissions
```

## अपेक्षित फ़ाइल नाम का फ़ॉर्मेट

```text
SUBJECT_RollNo_Name_TaskName_vNN.ext
PPS_R38_Harsh_RegistrationModule_v01.c
```

## यह क्या-क्या जाँचता है

- फ़ाइल का नाम तय किए गए पैटर्न से मेल खाता है या नहीं
- विषय कोड (subject code) आपकी अनुमत सूची में है या नहीं
- वर्ज़न `v00` तो नहीं है
- एक ही विषय + रोल नंबर + टास्क दोबारा जमा तो नहीं हुआ है
- कोई फ़ाइल खाली (empty) तो नहीं है
- सभी ज़रूरी विषय (required subjects) मौजूद हैं या नहीं (बदला जा सकता है)
- टीम लीडर के लिए वैकल्पिक `manifest.md` / `manifest.json`

## कॉन्फ़िगरेशन

`init` कमांड चलाएँ, फिर बनी हुई `submitkit.json` फ़ाइल में अपने कॉलेज या टीम के अनुसार `subjects`, `required_subjects`, या रेगुलर एक्सप्रेशन `pattern` बदल लें।

## योगदान और लाइसेंस

पहली बार योगदान करने वालों का स्वागत है — कृपया [CONTRIBUTING.md](CONTRIBUTING.md) देखें और `good first issue` लेबल वाले इश्यू चुनें।

लाइसेंस: MIT — पूरी जानकारी के लिए [LICENSE](LICENSE) देखें।
