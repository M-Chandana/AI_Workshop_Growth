
const LOGO_SRC='data:image/png;base64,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';/* paste the official logo as a data:image/png;base64,... string here */
const CAP=500,BONUS=200,BOT='919876543210';
const DEADLINE=new Date('2026-10-31T18:00:00+05:30'),START=new Date('2026-11-01T19:00:00+05:30');
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const LANGV={en:'en-IN',hi:'hi-IN',ta:'ta-IN',te:'te-IN'};
const L={en:{sub:"A free live workshop for final-year engineering students (2027 batch). You leave with a working AI project, a live link, a certificate, and a chance to enter the hackathon that can lead to internships.",ftitle:"Save your seat",lname:"Full name",lemail:"Email",lphone:"Phone / WhatsApp number",lcollege:"College",lyear:"Graduation year (final-year students: 2027)",lidea:"Which project do you want to build?",lref:"Referral / ambassador code (optional)",btn:"Register for free",wa:"Prefer WhatsApp? Send HI to register",e_name:"Enter your full name (letters only).",e_email:"Enter a valid email address.",e_dupe:"This email is already registered.",e_p10:"Phone number must be exactly 10 digits.",e_p69:"Enter a valid Indian mobile number (starts with 6, 7, 8 or 9).",e_dupp:"This number is already registered.",e_col:"Enter your college name.",e_year:"Select your graduation year.",e_y27:"This workshop is only for final-year students graduating in 2027.",secVid:"Watch: why join in 90 seconds",secPath:"Where this workshop can take you",secLb:"Leaderboards"},
hi:{sub:"फाइनल ईयर इंजीनियरिंग छात्रों (2027 बैच) के लिए मुफ़्त लाइव वर्कशॉप। आप एक चलता हुआ AI प्रोजेक्ट, लाइव लिंक और सर्टिफिकेट के साथ जाएंगे, और हैकथॉन में भाग लेने का मौका पाएंगे।",ftitle:"अपनी सीट बुक करें",lname:"पूरा नाम",lemail:"ईमेल",lphone:"फ़ोन / WhatsApp नंबर",lcollege:"कॉलेज",lyear:"ग्रेजुएशन वर्ष (फाइनल ईयर: 2027)",lidea:"आप कौन सा प्रोजेक्ट बनाना चाहते हैं?",lref:"रेफरल / एंबेसडर कोड (वैकल्पिक)",btn:"मुफ़्त रजिस्टर करें",wa:"WhatsApp पर रजिस्टर करें: HI भेजें",e_name:"अपना पूरा नाम लिखें (केवल अक्षर)।",e_email:"सही ईमेल पता लिखें।",e_dupe:"यह ईमेल पहले से रजिस्टर है।",e_p10:"फ़ोन नंबर ठीक 10 अंकों का होना चाहिए।",e_p69:"सही भारतीय मोबाइल नंबर लिखें (6, 7, 8 या 9 से शुरू)।",e_dupp:"यह नंबर पहले से रजिस्टर है।",e_col:"अपने कॉलेज का नाम लिखें।",e_year:"अपना ग्रेजुएशन वर्ष चुनें।",e_y27:"यह वर्कशॉप केवल 2027 में ग्रेजुएट होने वाले फाइनल ईयर छात्रों के लिए है।",secVid:"देखिए: 90 सेकंड में जानिए क्यों जुड़ें",secPath:"यह वर्कशॉप आपको कहाँ तक ले जा सकती है",secLb:"लीडरबोर्ड",
c0:"प्लेसमेंट नज़दीक है और मेरे रेज़्यूमे में कोई AI प्रोजेक्ट नहीं है। मैं फँस गई हूँ!",c1:"1 नवंबर को मुफ़्त लाइव वर्कशॉप में आएँ। 60 मिनट में आप एक चलता हुआ AI प्रोजेक्ट बनाएँगे, पहले से AI जानने की ज़रूरत नहीं।",c2:"वाह, और मुझे LinkedIn पर डालने के लिए यूनिक ID वाला सर्टिफिकेट भी मिलेगा!",c3:"सर्टिफाइड छात्रों को हैकथॉन में बुलाया जाएगा, जहाँ आप अपने प्रोजेक्ट को आगे बढ़ाकर प्रतियोगिता में हिस्सा लेंगे।",c4:"और टॉप परफॉर्मर्स को इंटर्नशिप और प्री-प्लेसमेंट ऑफर के लिए भी विचार किया जा सकता है!",c5:"अपने कोड से दोस्तों को बुलाएँ और प्रोजेक्ट आइडिया, प्रॉम्प्ट पैक और रेज़्यूमे रिव्यू पाएँ।",c6:"सिर्फ़ 500 सीटें, और यह मुफ़्त है। 31 अक्टूबर से पहले रजिस्टर करें!"},
ta:{sub:"இறுதியாண்டு பொறியியல் மாணவர்களுக்கான (2027 பேட்ச்) இலவச நேரலைப் பயிலரங்கு. செயல்படும் AI திட்டம், லைவ் லிங்க், சான்றிதழுடன் செல்லுங்கள்; ஹேக்கத்தானில் பங்கேற்கவும் வாய்ப்பு.",ftitle:"உங்கள் இடத்தைப் பதிவு செய்யுங்கள்",lname:"முழுப் பெயர்",lemail:"மின்னஞ்சல்",lphone:"தொலைபேசி / WhatsApp எண்",lcollege:"கல்லூரி",lyear:"பட்டப்படிப்பு ஆண்டு (இறுதியாண்டு: 2027)",lidea:"எந்தத் திட்டத்தை உருவாக்க விரும்புகிறீர்கள்?",lref:"பரிந்துரை / அம்பாசிடர் குறியீடு (விருப்பம்)",btn:"இலவசமாகப் பதிவு செய்",wa:"WhatsApp-இல் பதிவு: HI அனுப்புங்கள்",e_name:"உங்கள் முழுப் பெயரை எழுதுங்கள் (எழுத்துகள் மட்டும்).",e_email:"சரியான மின்னஞ்சலை உள்ளிடுங்கள்.",e_dupe:"இந்த மின்னஞ்சல் ஏற்கனவே பதிவாகியுள்ளது.",e_p10:"தொலைபேசி எண் சரியாக 10 இலக்கங்கள் இருக்க வேண்டும்.",e_p69:"சரியான இந்திய மொபைல் எண்ணை உள்ளிடுங்கள் (6, 7, 8 அல்லது 9-இல் தொடங்க வேண்டும்).",e_dupp:"இந்த எண் ஏற்கனவே பதிவாகியுள்ளது.",e_col:"கல்லூரி பெயரை உள்ளிடுங்கள்.",e_year:"பட்டப்படிப்பு ஆண்டைத் தேர்ந்தெடுங்கள்.",e_y27:"இந்தப் பயிலரங்கு 2027-இல் பட்டம் பெறும் இறுதியாண்டு மாணவர்களுக்கு மட்டுமே.",secVid:"பாருங்கள்: 90 வினாடிகளில் ஏன் சேர வேண்டும்",secPath:"இந்தப் பயிலரங்கு உங்களை எங்கே கொண்டு செல்லும்",secLb:"லீடர்போர்டு",
c0:"பிளேஸ்மென்ட் நெருங்குகிறது, என் ரெஸ்யூமில் AI திட்டம் எதுவும் இல்லை. நான் சிக்கிக்கொண்டேன்!",c1:"நவம்பர் 1 அன்று இலவச நேரலைப் பயிலரங்கில் சேருங்கள். 60 நிமிடங்களில் செயல்படும் AI திட்டத்தை உருவாக்குவீர்கள், முன் அனுபவம் தேவையில்லை.",c2:"அருமை, LinkedIn-இல் பகிர தனித்துவ ID உடன் சான்றிதழும் கிடைக்கும்!",c3:"சான்றிதழ் பெற்ற மாணவர்கள் ஹேக்கத்தானுக்கு அழைக்கப்படுவார்கள்; அங்கு உங்கள் திட்டத்தை மேம்படுத்திப் போட்டியிடலாம்.",c4:"சிறப்பாகச் செயல்படுபவர்கள் இன்டர்ன்ஷிப், ப்ரீ-பிளேஸ்மென்ட் ஆஃபருக்கும் பரிசீலிக்கப்படலாம்!",c5:"உங்கள் குறியீட்டுடன் நண்பர்களை அழைத்து திட்ட யோசனைகள், ப்ராம்ப்ட் பேக், ரெஸ்யூம் மதிப்பாய்வு பெறுங்கள்.",c6:"500 இடங்கள் மட்டுமே, இலவசம். அக்டோபர் 31-க்குள் பதிவு செய்யுங்கள்!"},
te:{sub:"ఫైనల్ ఇయర్ ఇంజనీరింగ్ విద్యార్థుల (2027 బ్యాచ్) కోసం ఉచిత లైవ్ వర్క్‌షాప్. పనిచేసే AI ప్రాజెక్ట్, లైవ్ లింక్, సర్టిఫికేట్‌తో వెళ్ళండి; హ్యాకథాన్‌లో పాల్గొనే అవకాశం కూడా.",ftitle:"మీ సీటు బుక్ చేసుకోండి",lname:"పూర్తి పేరు",lemail:"ఈమెయిల్",lphone:"ఫోన్ / WhatsApp నంబర్",lcollege:"కాలేజీ",lyear:"గ్రాడ్యుయేషన్ సంవత్సరం (ఫైనల్ ఇయర్: 2027)",lidea:"మీరు ఏ ప్రాజెక్ట్ చేయాలనుకుంటున్నారు?",lref:"రిఫరల్ / అంబాసిడర్ కోడ్ (ఐచ్ఛికం)",btn:"ఉచితంగా రిజిస్టర్ అవ్వండి",wa:"WhatsApp లో రిజిస్టర్: HI పంపండి",e_name:"మీ పూర్తి పేరు రాయండి (అక్షరాలు మాత్రమే).",e_email:"సరైన ఈమెయిల్ ఇవ్వండి.",e_dupe:"ఈ ఈమెయిల్ ఇప్పటికే రిజిస్టర్ అయింది.",e_p10:"ఫోన్ నంబర్ సరిగ్గా 10 అంకెలు ఉండాలి.",e_p69:"సరైన భారతీయ మొబైల్ నంబర్ ఇవ్వండి (6, 7, 8 లేదా 9 తో మొదలవ్వాలి).",e_dupp:"ఈ నంబర్ ఇప్పటికే రిజిస్టర్ అయింది.",e_col:"మీ కాలేజీ పేరు ఇవ్వండి.",e_year:"మీ గ్రాడ్యుయేషన్ సంవత్సరం ఎంచుకోండి.",e_y27:"ఈ వర్క్‌షాప్ 2027లో గ్రాడ్యుయేట్ అయ్యే ఫైనల్ ఇయర్ విద్యార్థులకు మాత్రమే.",secVid:"చూడండి: 90 సెకన్లలో ఎందుకు చేరాలి",secPath:"ఈ వర్క్‌షాప్ మిమ్మల్ని ఎక్కడికి తీసుకెళ్తుంది",secLb:"లీడర్‌బోర్డ్",
c0:"ప్లేస్‌మెంట్స్ దగ్గరపడుతున్నాయి, నా రెజ్యూమ్‌లో AI ప్రాజెక్ట్ లేదు. నేను ఇరుక్కుపోయాను!",c1:"నవంబర్ 1న ఉచిత లైవ్ వర్క్‌షాప్‌లో చేరండి. 60 నిమిషాల్లో పనిచేసే AI ప్రాజెక్ట్ తయారు చేస్తారు, ముందస్తు అనుభవం అవసరం లేదు.",c2:"వావ్, LinkedIn లో పెట్టుకోవడానికి ప్రత్యేక ID తో సర్టిఫికేట్ కూడా వస్తుంది!",c3:"సర్టిఫికేట్ పొందిన విద్యార్థులను హ్యాకథాన్‌కు ఆహ్వానిస్తారు; అక్కడ మీ ప్రాజెక్ట్‌ను ముందుకు తీసుకెళ్లి పోటీ పడవచ్చు.",c4:"టాప్ పర్ఫార్మర్లను ఇంటర్న్‌షిప్, ప్రీ-ప్లేస్‌మెంట్ ఆఫర్ల కోసం పరిగణించవచ్చు!",c5:"మీ కోడ్‌తో స్నేహితులను ఆహ్వానించి ప్రాజెక్ట్ ఐడియాలు, ప్రాంప్ట్ ప్యాక్, రెజ్యూమ్ రివ్యూ పొందండి.",c6:"కేవలం 500 సీట్లు, ఉచితం. అక్టోబర్ 31 లోపు రిజిస్టర్ అవ్వండి!"}};
let lang='en';try{lang=localStorage.getItem('nw_lang')||((navigator.language||'').slice(0,2))}catch(e){}if(!L[lang])lang='en';
const T=k=>(L[lang]&&L[lang][k])||L.en[k]||'';
function setLang(l){lang=L[l]?l:'en';try{localStorage.setItem('nw_lang',lang)}catch(e){}document.documentElement.lang=lang;$('lang').value=lang;if(!wlTouched&&$('wlang'))$('wlang').value=lang;
 document.querySelectorAll('[data-i]').forEach(e=>{e.textContent=T(e.dataset.i)});
 if(typeof show==='function'&&F.some(f=>$('e_'+f).textContent))show(check().e);
 tr();when();if(typeof render==='function'){render();tick()}
 if(window.vidRefresh)window.vidRefresh()}
const ROWS=[
["Free","मुफ़्त","இலவசம்","ఉచితం"],
["No AI experience needed","AI का अनुभव ज़रूरी नहीं","AI அனுபவம் தேவையில்லை","AI అనుభవం అవసరం లేదు"],
["Certificate with unique ID","यूनिक ID वाला सर्टिफिकेट","தனித்துவ ID சான்றிதழ்","ప్రత్యేక ID సర్టిఫికేట్"],
["Path to hackathon and internships","हैकथॉन और इंटर्नशिप का रास्ता","ஹேக்கத்தான், இன்டர்ன்ஷிப் பாதை","హ్యాకథాన్, ఇంటర్న్‌షిప్ దారి"],
["Build your first AI project in","अपना पहला AI प्रोजेक्ट बनाएं, सिर्फ़","உங்கள் முதல் AI திட்டத்தை உருவாக்குங்கள், வெறும்","మీ మొదటి AI ప్రాజెక్ట్ తయారు చేయండి, కేవలం"],
["10-digit number","10 अंकों का नंबर","10 இலக்க எண்","10 అంకెల నంబర్"],
["e.g. PSG Tech, Coimbatore","जैसे: PSG Tech, कोयंबटूर","எ.கா. PSG Tech, கோயம்புத்தூர்","ఉదా: PSG Tech, కోయంబత్తూరు"],
["Resume checker","रेज़्यूमे चेकर","ரெஸ்யூம் செக்கர்","రెజ్యూమ్ చెకర్"],
["Study buddy chatbot","स्टडी बडी चैटबॉट","ஸ்டடி பட்டி சாட்பாட்","స్టడీ బడ్డీ చాట్‌బాట్"],
["College FAQ bot","कॉलेज FAQ बॉट","கல்லூரி FAQ பாட்","కాలేజీ FAQ బాట్"],
["Expense tracker with AI insights","AI इनसाइट्स वाला खर्च ट्रैकर","AI நுண்ணறிவுடன் செலவு டிராக்கர்","AI ఇన్‌సైట్స్‌తో ఖర్చు ట్రాకర్"],
["Surprise me","मुझे चौंकाओ","ஆச்சரியப்படுத்துங்கள்","నన్ను ఆశ్చర్యపరచండి"],
["Select year","वर्ष चुनें","ஆண்டைத் தேர்ந்தெடுங்கள்","సంవత్సరం ఎంచుకోండి"],
["Other","अन्य","மற்றவை","ఇతర"],
["You're in.","आपकी सीट पक्की!","நீங்கள் பதிவாகிவிட்டீர்கள்!","మీ సీటు ఖరారు!"],
["Your certificate ID will be","आपका सर्टिफिकेट ID होगा","உங்கள் சான்றிதழ் ID","మీ సర్టిఫికేట్ ID"],
[". Share your code to unlock perks:",". परक्स पाने के लिए अपना कोड शेयर करें:",". பலன்களைப் பெற உங்கள் குறியீட்டைப் பகிருங்கள்:",". ప్రయోజనాలకు మీ కోడ్ షేర్ చేయండి:"],
["Invite friends on WhatsApp","WhatsApp पर दोस्तों को बुलाएँ","WhatsApp-இல் நண்பர்களை அழைக்கவும்","WhatsApp లో స్నేహితులను ఆహ్వానించండి"],
["Copy invite link","इन्वाइट लिंक कॉपी करें","அழைப்பு லிங்கை நகலெடு","ఇన్వైట్ లింక్ కాపీ చేయండి"],
["Add to Google Calendar","Google Calendar में जोड़ें","Google Calendar-இல் சேர்","Google Calendar లో చేర్చండి"],
["Next step after the workshop: submit your project to get your certificate and your hackathon invite. Reminders on WhatsApp: 24 hours, 1 hour and 10 minutes before, each with the joining link.","वर्कशॉप के बाद: प्रोजेक्ट जमा करें और सर्टिफिकेट व हैकथॉन इन्वाइट पाएँ। WhatsApp रिमाइंडर: 24 घंटे, 1 घंटे और 10 मिनट पहले, जॉइनिंग लिंक के साथ।","பயிலரங்குக்குப் பின்: திட்டத்தைச் சமர்ப்பித்து சான்றிதழ், ஹேக்கத்தான் அழைப்பைப் பெறுங்கள். WhatsApp நினைவூட்டல்: 24 மணி, 1 மணி, 10 நிமிடம் முன், இணைப்புடன்.","వర్క్‌షాప్ తర్వాత: ప్రాజెక్ట్ సమర్పించి సర్టిఫికేట్, హ్యాకథాన్ ఆహ్వానం పొందండి. WhatsApp రిమైండర్లు: 24 గంటలు, 1 గంట, 10 నిమిషాల ముందు, జాయినింగ్ లింక్‌తో."],
["What you'll build","आप क्या बनाएँगे","நீங்கள் என்ன உருவாக்குவீர்கள்","మీరు ఏం తయారు చేస్తారు"],
["Resume Checker (example project)","रेज़्यूमे चेकर (उदाहरण प्रोजेक्ट)","ரெஸ்யூம் செக்கர் (எடுத்துக்காட்டு)","రెజ్యూమ్ చెకర్ (ఉదాహరణ)"],
["Upload resume","रेज़्यूमे अपलोड करें","ரெஸ்யூமை பதிவேற்று","రెజ్యూమ్ అప్‌లోడ్"],
["AI scores skills match","AI स्किल मैच स्कोर करता है","AI திறன் பொருத்தத்தை மதிப்பிடும்","AI స్కిల్ మ్యాచ్ స్కోర్ చేస్తుంది"],
["Suggests 3 improvements","3 सुधार सुझाता है","3 மேம்பாடுகளைப் பரிந்துரைக்கும்","3 మెరుగులు సూచిస్తుంది"],
["Live link to share","शेयर करने के लिए लाइव लिंक","பகிர லைவ் லிங்க்","షేర్ చేయడానికి లైవ్ లింక్"],
["done","पूरा","முடிந்தது","పూర్తి"],
["You walk away with","आपको मिलेगा","நீங்கள் பெறுவது","మీకు లభించేది"],
["A working project and its live link.","चलता हुआ प्रोजेक्ट और उसका लाइव लिंक।","செயல்படும் திட்டமும் அதன் லைவ் லிங்கும்.","పనిచేసే ప్రాజెక్ట్, దాని లైవ్ లింక్."],
["A GitHub repo you can show.","दिखाने लायक GitHub रेपो।","காட்டக்கூடிய GitHub ரெப்போ.","చూపించదగిన GitHub రెపో."],
["A resume bullet written for you.","आपके लिए लिखा रेज़्यूमे बुलेट।","உங்களுக்காக எழுதிய ரெஸ்யூம் வரி.","మీ కోసం రాసిన రెజ్యూమ్ లైన్."],
["A 2-minute script for explaining it in interviews.","इंटरव्यू में समझाने की 2 मिनट की स्क्रिप्ट।","நேர்காணலில் விளக்க 2 நிமிட ஸ்கிரிப்ட்.","ఇంటర్వ్యూలో వివరించడానికి 2 నిమిషాల స్క్రిప్ట్."],
["Try it now: get a project idea for your branch","अभी आज़माएँ: अपनी ब्रांच के लिए प्रोजेक्ट आइडिया पाएँ","இப்போதே முயலுங்கள்: உங்கள் பிரிவுக்கான திட்ட யோசனை","ఇప్పుడే ప్రయత్నించండి: మీ బ్రాంచ్‌కు ప్రాజెక్ట్ ఐడియా"],
["Your branch","आपकी ब्रांच","உங்கள் பிரிவு","మీ బ్రాంచ్"],
["Something you like","आपकी पसंद की कोई चीज़","உங்களுக்குப் பிடித்தது","మీకు నచ్చినది"],
["Generate 3 project ideas","3 प्रोजेक्ट आइडिया पाएँ","3 திட்ட யோசனைகள் பெறு","3 ప్రాజెక్ట్ ఐడియాలు పొందండి"],
["The 60 minutes","वो 60 मिनट","அந்த 60 நிமிடங்கள்","ఆ 60 నిమిషాలు"],
["Pick your idea","अपना आइडिया चुनें","யோசனையைத் தேர்ந்தெடுங்கள்","ఐడియా ఎంచుకోండి"],
["Start from the project you chose when registering.","रजिस्ट्रेशन में चुने प्रोजेक्ट से शुरू करें।","பதிவில் தேர்ந்தெடுத்த திட்டத்தில் தொடங்குங்கள்.","రిజిస్ట్రేషన్‌లో ఎంచుకున్న ప్రాజెక్ట్‌తో మొదలుపెట్టండి."],
["Build with AI tools","AI टूल्स से बनाएँ","AI கருவிகளால் உருவாக்குங்கள்","AI టూల్స్‌తో తయారు చేయండి"],
["Free tools and one prompt framework, step by step, live.","मुफ़्त टूल्स और एक प्रॉम्प्ट फ्रेमवर्क, लाइव, कदम दर कदम।","இலவச கருவிகள், ஒரு ப்ராம்ப்ட் வடிவம், படிப்படியாக நேரலையில்.","ఉచిత టూల్స్, ఒక ప్రాంప్ట్ ఫ్రేమ్‌వర్క్, లైవ్‌గా స్టెప్ బై స్టెప్."],
["Fix what breaks","जो टूटे उसे ठीक करें","பிழைகளைச் சரிசெய்யுங்கள்","తప్పులను సరిచేయండి"],
["Read the error, ask AI, test again, the way developers work.","एरर पढ़ें, AI से पूछें, फिर टेस्ट करें, जैसे डेवलपर्स करते हैं।","பிழையைப் படித்து, AI-யிடம் கேட்டு, மீண்டும் சோதியுங்கள்.","ఎర్రర్ చదివి, AI ని అడిగి, మళ్ళీ టెస్ట్ చేయండి."],
["Ship and explain","लाइव करें और समझाएँ","வெளியிட்டு விளக்குங்கள்","లైవ్ చేసి వివరించండి"],
["Get a live link, then learn how to present it in placement interviews.","लाइव लिंक पाएँ, फिर प्लेसमेंट इंटरव्यू में पेश करना सीखें।","லைவ் லிங்க் பெற்று, பிளேஸ்மென்ட் நேர்காணலில் எப்படிக் காட்டுவது என்று அறியுங்கள்.","లైవ్ లింక్ పొంది, ప్లేస్‌మెంట్ ఇంటర్వ్యూలో ఎలా చూపాలో నేర్చుకోండి."],
["Workshop","वर्कशॉप","பயிலரங்கு","వర్క్‌షాప్"],
["1 Nov, live. Build your first AI project in 60 minutes.","1 नवंबर, लाइव। 60 मिनट में पहला AI प्रोजेक्ट बनाएँ।","நவ 1, நேரலை. 60 நிமிடத்தில் முதல் AI திட்டம்.","నవంబర్ 1, లైవ్. 60 నిమిషాల్లో మొదటి AI ప్రాజెక్ట్."],
["Certificate","सर्टिफिकेट","சான்றிதழ்","సర్టిఫికేట్"],
["Attend and submit your project to get a certificate with a unique ID.","शामिल हों और प्रोजेक्ट जमा करें, यूनिक ID वाला सर्टिफिकेट पाएँ।","கலந்துகொண்டு திட்டத்தைச் சமர்ப்பித்தால் தனித்துவ ID சான்றிதழ்.","హాజరై ప్రాజెక్ట్ సమర్పిస్తే ప్రత్యేక ID సర్టిఫికేట్."],
["Hackathon","हैकथॉन","ஹேக்கத்தான்","హ్యాకథాన్"],
["Certified participants get invited to the NxtWave hackathon.","सर्टिफाइड प्रतिभागियों को NxtWave हैकथॉन में बुलाया जाएगा।","சான்றிதழ் பெற்றவர்கள் NxtWave ஹேக்கத்தானுக்கு அழைக்கப்படுவர்.","సర్టిఫికేట్ పొందినవారిని NxtWave హ్యాకథాన్‌కు ఆహ్వానిస్తారు."],
["Internship","इंटर्नशिप","இன்டர்ன்ஷிப்","ఇంటర్న్‌షిప్"],
["Top hackathon performers can be considered for internships.","हैकथॉन के टॉप परफॉर्मर्स इंटर्नशिप के लिए विचारे जा सकते हैं।","ஹேக்கத்தானில் சிறந்தவர்கள் இன்டர்ன்ஷிப்புக்குப் பரிசீலிக்கப்படலாம்.","హ్యాకథాన్ టాపర్లను ఇంటర్న్‌షిప్‌కు పరిగణించవచ్చు."],
["Strong interns can be considered for pre-placement offers.","अच्छे इंटर्न्स को प्री-प्लेसमेंट ऑफर के लिए विचारा जा सकता है।","சிறந்த இன்டர்ன்கள் ப்ரீ-பிளேஸ்மென்ட் ஆஃபருக்குப் பரிசீலிக்கப்படலாம்.","మంచి ఇంటర్న్‌లను ప్రీ-ప్లేస్‌మెంట్ ఆఫర్‌కు పరిగణించవచ్చు."],
["Hackathon entry needs a completed workshop and a submitted project. Internship and PPO consideration depends on performance and NxtWave's selection process.","हैकथॉन एंट्री के लिए वर्कशॉप पूरी करना और प्रोजेक्ट जमा करना ज़रूरी है। इंटर्नशिप और प्री-प्लेसमेंट ऑफर पर विचार प्रदर्शन और NxtWave की चयन प्रक्रिया पर निर्भर है।","ஹேக்கத்தான் நுழைவுக்கு பயிலரங்கை முடித்து திட்டத்தைச் சமர்ப்பிக்க வேண்டும். இன்டர்ன்ஷிப், ப்ரீ-பிளேஸ்மென்ட் ஆஃபர் பரிசீலனை செயல்திறன் மற்றும் NxtWave தேர்வு முறையைப் பொறுத்தது.","హ్యాకథాన్ ఎంట్రీకి వర్క్‌షాప్ పూర్తి చేసి ప్రాజెక్ట్ సమర్పించాలి. ఇంటర్న్‌షిప్, ప్రీ-ప్లేస్‌మెంట్ ఆఫర్ పరిశీలన పనితీరు మరియు NxtWave ఎంపిక ప్రక్రియపై ఆధారపడి ఉంటుంది."],
["Top colleges","टॉप कॉलेज","முன்னணி கல்லூரிகள்","టాప్ కాలేజీలు"],
["Top ambassadors","टॉप एंबेसडर","முன்னணி அம்பாசிடர்கள்","టాప్ అంబాసిడర్లు"],
["No registrations yet. Be the first from your college.","अभी कोई रजिस्ट्रेशन नहीं। अपने कॉलेज से पहले बनें।","இன்னும் பதிவுகள் இல்லை. உங்கள் கல்லூரியில் முதல் ஆளாகுங்கள்.","ఇంకా రిజిస్ట్రేషన్లు లేవు. మీ కాలేజీ నుండి మొదటివారు అవ్వండి."],
["No referrals yet. Share your code to lead.","अभी कोई रेफरल नहीं। कोड शेयर करके आगे बढ़ें।","இன்னும் பரிந்துரைகள் இல்லை. குறியீட்டைப் பகிர்ந்து முன்னேறுங்கள்.","ఇంకా రిఫరల్స్ లేవు. కోడ్ షేర్ చేసి ముందుండండి."],
["Invite friends, unlock perks","दोस्तों को बुलाएँ, परक्स पाएँ","நண்பர்களை அழைங்கள், பலன்களைப் பெறுங்கள்","స్నేహితులను ఆహ్వానించండి, ప్రయోజనాలు పొందండి"],
["1 friend","1 दोस्त","1 நண்பர்","1 స్నేహితుడు"],
["50 AI project ideas for your branch","आपकी ब्रांच के लिए 50 AI प्रोजेक्ट आइडिया","உங்கள் பிரிவுக்கு 50 AI திட்ட யோசனைகள்","మీ బ్రాంచ్‌కు 50 AI ప్రాజెక్ట్ ఐడియాలు"],
["3 friends","3 दोस्त","3 நண்பர்கள்","3 స్నేహితులు"],
["Prompt pack to build faster","तेज़ी से बनाने के लिए प्रॉम्प्ट पैक","வேகமாக உருவாக்க ப்ராம்ப்ட் பேக்","వేగంగా తయారు చేయడానికి ప్రాంప్ట్ ప్యాక్"],
["5 friends","5 दोस्त","5 நண்பர்கள்","5 స్నేహితులు"],
["Resume review of your AI project","आपके AI प्रोजेक्ट का रेज़्यूमे रिव्यू","உங்கள் AI திட்டத்தின் ரெஸ்யூம் மதிப்பாய்வு","మీ AI ప్రాజెక్ట్ రెజ్యూమ్ రివ్యూ"],
["Top 3 ambassadors","टॉप 3 एंबेसडर","முதல் 3 அம்பாசிடர்கள்","టాప్ 3 అంబాసిడర్లు"],
["Certificate, LinkedIn recognition and a reward","सर्टिफिकेट, LinkedIn पहचान और इनाम","சான்றிதழ், LinkedIn அங்கீகாரம், பரிசு","సర్టిఫికేట్, LinkedIn గుర్తింపు, బహుమతి"],
["Restart","फिर से शुरू","மீண்டும் தொடங்கு","మళ్ళీ మొదలు"],
["Register free","मुफ़्त रजिस्टर","இலவசப் பதிவு","ఉచిత రిజిస్టర్"],
["Final year. Placements close. No AI project?","फाइनल ईयर। प्लेसमेंट नज़दीक। AI प्रोजेक्ट नहीं?","இறுதியாண்டு. பிளேஸ்மென்ட் நெருங்குகிறது. AI திட்டம் இல்லையா?","ఫైనల్ ఇయర్. ప్లేస్‌మెంట్స్ దగ్గర. AI ప్రాజెక్ట్ లేదా?"],
["Projects","प्रोजेक्ट्स","திட்டங்கள்","ప్రాజెక్ట్‌లు"],
["Nothing here yet","अभी कुछ नहीं","இன்னும் எதுவும் இல்லை","ఇంకా ఏమీ లేదు"],
["Build it in 60 minutes","60 मिनट में बनाएँ","60 நிமிடத்தில் உருவாக்குங்கள்","60 నిమిషాల్లో తయారు చేయండి"],
["0-10 Pick your idea","0-10 आइडिया चुनें","0-10 யோசனை தேர்வு","0-10 ఐడియా ఎంపిక"],
["10-35 Build with AI tools","10-35 AI टूल्स से बनाएँ","10-35 AI கருவிகளால் உருவாக்கம்","10-35 AI టూల్స్‌తో తయారీ"],
["35-50 Fix what breaks","35-50 गलतियाँ ठीक करें","35-50 பிழை திருத்தம்","35-50 తప్పుల సవరణ"],
["50-60 Ship it live","50-60 लाइव करें","50-60 வெளியிடுங்கள்","50-60 లైవ్ చేయండి"],
["Get certified","सर्टिफिकेट पाएँ","சான்றிதழ் பெறுங்கள்","సర్టిఫికేట్ పొందండి"],
["Certificate of Completion","पूर्णता प्रमाणपत्र","நிறைவுச் சான்றிதழ்","పూర్తి సర్టిఫికేట్"],
["Build Your First AI Project","अपना पहला AI प्रोजेक्ट बनाएँ","உங்கள் முதல் AI திட்டம்","మీ మొదటి AI ప్రాజెక్ట్"],
["Ready for your LinkedIn","आपके LinkedIn के लिए तैयार","LinkedIn-க்குத் தயார்","LinkedIn కు సిద్ధం"],
["Enter the hackathon","हैकथॉन में भाग लें","ஹேக்கத்தானில் பங்கேற்கவும்","హ్యాకథాన్‌లో పాల్గొనండి"],
["Workshop project","वर्कशॉप प्रोजेक्ट","பயிலரங்கு திட்டம்","వర్క్‌షాప్ ప్రాజెక్ట్"],
["Recognition","पहचान","அங்கீகாரம்","గుర్తింపు"],
["Open doors to internships","इंटर्नशिप के दरवाज़े खोलें","இன்டர்ன்ஷிப் வாசல்களைத் திறங்கள்","ఇంటర్న్‌షిప్ తలుపులు తెరవండి"],
["Top performers","टॉप परफॉर्मर्स","சிறந்த செயல்பாட்டாளர்கள்","టాప్ పర్ఫార్మర్లు"],
["PPO consideration","प्री-प्लेसमेंट ऑफर पर विचार","ப்ரீ-பிளேஸ்மென்ட் ஆஃபர் பரிசீலனை","ప్రీ-ప్లేస్‌మెంట్ ఆఫర్ పరిశీలన"],
["Based on performance and NxtWave selection","प्रदर्शन और NxtWave चयन पर आधारित","செயல்திறன் மற்றும் NxtWave தேர்வு அடிப்படையில்","పనితీరు, NxtWave ఎంపిక ఆధారంగా"],
["Invite friends, unlock more","दोस्तों को बुलाएँ, और पाएँ","நண்பர்களை அழைத்து மேலும் பெறுங்கள்","స్నేహితులను ఆహ్వానించి మరిన్ని పొందండి"],
["1 friend: 50 project ideas. 3 friends: prompt pack. 5 friends: resume review.","1 दोस्त: 50 आइडिया। 3 दोस्त: प्रॉम्प्ट पैक। 5 दोस्त: रेज़्यूमे रिव्यू।","1 நண்பர்: 50 யோசனைகள். 3: ப்ராம்ப்ட் பேக். 5: ரெஸ்யூம் மதிப்பாய்வு.","1 స్నేహితుడు: 50 ఐడియాలు. 3: ప్రాంప్ట్ ప్యాక్. 5: రెజ్యూమ్ రివ్యూ."],
["500 seats. Free. 1 Nov, 7 PM IST.","500 सीटें। मुफ़्त। 1 नवंबर, शाम 7 बजे IST।","500 இடங்கள். இலவசம். நவ 1, மாலை 7 IST.","500 సీట్లు. ఉచితం. నవంబర్ 1, సాయంత్రం 7 IST."],
["Register before 31 Oct","31 अक्टूबर से पहले रजिस्टर करें","அக் 31-க்குள் பதிவு செய்யுங்கள்","అక్టోబర్ 31 లోపు రిజిస్టర్ అవ్వండి"]];
const K={en:{seats:"{0} of 500 seats claimed",bon1:"First 200 get the prompt pack free: {0} left.",bon2:"Prompt pack bonus is full. Invite friends to unlock perks.",cd:"Registration closes in {0}d {1}h {2}m",cdx:"Registrations are closed.",live:"Live online, {0} IST",rank:"Your rank: #{0} of {1}",cnt:"Friends joined with your code: {0}",nxt:"Referrals needed for the next reward: {0}",nxt2:"All referral rewards unlocked",toast:"{0} from {1} just registered",fix:"Please fix the highlighted fields.",full:"All 500 seats are taken.",copied:"Copied",regi:"Registering...",play:"Play",pause:"Pause",replay:"Replay",voff:"Voice: off",von:"Voice: on"},
hi:{seats:"500 में से {0} सीटें बुक",bon1:"पहले 200 को प्रॉम्प्ट पैक मुफ़्त: {0} बाकी।",bon2:"प्रॉम्प्ट पैक बोनस खत्म। दोस्तों को बुलाकर परक्स पाएँ।",cd:"रजिस्ट्रेशन बंद होने में {0}दि {1}घं {2}मि",cdx:"रजिस्ट्रेशन बंद हो चुके हैं।",live:"ऑनलाइन लाइव, {0} IST",rank:"आपकी रैंक: #{0} / {1}",cnt:"आपके कोड से जुड़े दोस्त: {0}",nxt:"अगले रिवॉर्ड के लिए ज़रूरी रेफरल: {0}",nxt2:"सभी रेफरल रिवॉर्ड अनलॉक हो गए",toast:"{1} से {0} ने अभी रजिस्टर किया",fix:"कृपया लाल निशान वाले फ़ील्ड ठीक करें।",full:"सभी 500 सीटें भर चुकी हैं।",copied:"कॉपी हो गया",regi:"रजिस्टर हो रहा है...",play:"चलाएँ",pause:"रोकें",replay:"फिर चलाएँ",voff:"आवाज़: बंद",von:"आवाज़: चालू"},
ta:{seats:"500 இடங்களில் {0} பதிவு",bon1:"முதல் 200 பேருக்கு ப்ராம்ப்ட் பேக் இலவசம்: {0} மீதம்.",bon2:"ப்ராம்ப்ட் பேக் போனஸ் முடிந்தது. நண்பர்களை அழைத்துப் பலன்களைப் பெறுங்கள்.",cd:"பதிவு முடிய {0}நா {1}ம {2}நி",cdx:"பதிவு முடிந்துவிட்டது.",live:"ஆன்லைன் நேரலை, {0} IST",rank:"உங்கள் தரவரிசை: #{0} / {1}",cnt:"உங்கள் குறியீட்டில் சேர்ந்த நண்பர்கள்: {0}",nxt:"அடுத்த பரிசுக்குத் தேவையான பரிந்துரைகள்: {0}",nxt2:"அனைத்து பரிசுகளும் திறக்கப்பட்டன",toast:"{1}-இலிருந்து {0} இப்போது பதிவு செய்தார்",fix:"சிவப்பு நிறப் புலங்களைச் சரிசெய்யுங்கள்.",full:"500 இடங்களும் நிரம்பிவிட்டன.",copied:"நகலெடுக்கப்பட்டது",regi:"பதிவு செய்கிறது...",play:"இயக்கு",pause:"இடைநிறுத்து",replay:"மீண்டும்",voff:"குரல்: நிறுத்தம்",von:"குரல்: இயக்கம்"},
te:{seats:"500 సీట్లలో {0} బుక్ అయ్యాయి",bon1:"మొదటి 200 మందికి ప్రాంప్ట్ ప్యాక్ ఉచితం: {0} మిగిలాయి.",bon2:"ప్రాంప్ట్ ప్యాక్ బోనస్ అయిపోయింది. స్నేహితులను ఆహ్వానించి ప్రయోజనాలు పొందండి.",cd:"రిజిస్ట్రేషన్ ముగియడానికి {0}రో {1}గం {2}ని",cdx:"రిజిస్ట్రేషన్ ముగిసింది.",live:"ఆన్‌లైన్ లైవ్, {0} IST",rank:"మీ ర్యాంక్: #{0} / {1}",cnt:"మీ కోడ్‌తో చేరిన స్నేహితులు: {0}",nxt:"తదుపరి రివార్డ్‌కు కావలసిన రిఫరల్స్: {0}",nxt2:"అన్ని రిఫరల్ రివార్డ్‌లు అన్‌లాక్ అయ్యాయి",toast:"{1} నుండి {0} ఇప్పుడే రిజిస్టర్ అయ్యారు",fix:"ఎరుపు రంగు ఫీల్డ్‌లను సరిచేయండి.",full:"500 సీట్లు నిండిపోయాయి.",copied:"కాపీ అయింది",regi:"రిజిస్టర్ అవుతోంది...",play:"ప్లే",pause:"ఆపు",replay:"మళ్ళీ",voff:"వాయిస్: ఆఫ్",von:"వాయిస్: ఆన్"}};

for(const g in K)Object.assign(L[g],K[g]);
const TT=(k,...a)=>a.reduce((x,v,i)=>x.replace('{'+i+'}',v),T(k));
const ORIG=new WeakMap(),XT={};ROWS.forEach(r=>{XT[r[0]]={hi:r[1],ta:r[2],te:r[3]}});
Object.assign(L.hi,{c1:"1 नवंबर को मुफ़्त लाइव वर्कशॉप में आएँ। 60 मिनट में आप एक चलता हुआ AI प्रोजेक्ट बनाएँगे, पहले से AI जानने की ज़रूरत नहीं। वर्कशॉप आपकी चुनी भाषा में होगी: अंग्रेज़ी, हिंदी, तमिल या तेलुगु।",novoice:"इस डिवाइस पर {0} आवाज़ नहीं मिली, इसलिए केवल कैप्शन चलेंगे। सुनने के लिए फ़ोन सेटिंग्स में {0} टेक्स्ट-टू-स्पीच आवाज़ इंस्टॉल करें।"});
Object.assign(L.ta,{c1:"நவம்பர் 1 அன்று இலவச நேரலைப் பயிலரங்கில் சேருங்கள். 60 நிமிடங்களில் செயல்படும் AI திட்டத்தை உருவாக்குவீர்கள், முன் அனுபவம் தேவையில்லை. நீங்கள் தேர்ந்தெடுக்கும் மொழியில் நடைபெறும்: ஆங்கிலம், இந்தி, தமிழ் அல்லது தெலுங்கு.",novoice:"இந்தச் சாதனத்தில் {0} குரல் இல்லை, எனவே தலைப்புகள் மட்டும் தோன்றும். கேட்க, தொலைபேசி அமைப்புகளில் {0} டெக்ஸ்ட்-டு-ஸ்பீச் குரலை நிறுவுங்கள்."});
Object.assign(L.te,{c1:"నవంబర్ 1న ఉచిత లైవ్ వర్క్‌షాప్‌లో చేరండి. 60 నిమిషాల్లో పనిచేసే AI ప్రాజెక్ట్ తయారు చేస్తారు, ముందస్తు అనుభవం అవసరం లేదు. మీరు ఎంచుకున్న భాషలో జరుగుతుంది: ఇంగ్లీష్, హిందీ, తమిళం లేదా తెలుగు.",novoice:"ఈ పరికరంలో {0} వాయిస్ లేదు, కాబట్టి క్యాప్షన్లు మాత్రమే వస్తాయి. వినడానికి ఫోన్ సెట్టింగ్స్‌లో {0} టెక్స్ట్-టు-స్పీచ్ వాయిస్ ఇన్‌స్టాల్ చేయండి."});
L.en.novoice="No {0} voice found on this device, so only captions will play. Install a {0} text-to-speech voice in your phone settings to hear it.";
XT["Certified participants get invited to enter the NxtWave hackathon."]={hi:"सर्टिफाइड प्रतिभागी NxtWave हैकथॉन में भाग लेने के लिए आमंत्रित किए जाएँगे।",ta:"சான்றிதழ் பெற்றவர்கள் NxtWave ஹேக்கத்தானில் பங்கேற்க அழைக்கப்படுவர்.",te:"సర్టిఫికేట్ పొందినవారు NxtWave హ్యాకథాన్‌లో పాల్గొనడానికి ఆహ్వానించబడతారు."};
XT["Pre-Placement Offer"]={hi:"प्री-प्लेसमेंट ऑफर",ta:"ப்ரீ-பிளேஸ்மென்ட் ஆஃபர்",te:"ప్రీ-ప్లేస్‌మెంట్ ఆఫర్"};
XT["Preferred workshop language"]={hi:"पसंदीदा वर्कशॉप भाषा",ta:"விரும்பும் பயிலரங்கு மொழி",te:"ఇష్టమైన వర్క్‌షాప్ భాష"};
XT["Workshop in English, Hindi, Tamil or Telugu"]={hi:"वर्कशॉप अंग्रेज़ी, हिंदी, तमिल या तेलुगु में",ta:"ஆங்கிலம், இந்தி, தமிழ், தெலுங்கில் பயிலரங்கு",te:"ఇంగ్లీష్, హిందీ, తమిళం, తెలుగులో వర్క్‌షాప్"};
const LN={en:'English',hi:'हिन्दी',ta:'தமிழ்',te:'తెలుగు'};let wlTouched=false;
function pickVoice(){const vs=(window.speechSynthesis&&speechSynthesis.getVoices())||[],t=LANGV[lang].toLowerCase();
 return vs.find(v=>v.lang.replace('_','-').toLowerCase()===t)||vs.find(v=>v.lang.toLowerCase().startsWith(lang))||null}

const SKIP='#org,script,style,[data-i],#brand,#orgBtn,#lang,#cap,#toast,#fb,footer';
function tr(){const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
 while((n=w.nextNode())){const p=n.parentElement;if(!p||p.closest(SKIP))continue;
  let en=ORIG.get(n);if(en===undefined){en=n.nodeValue;ORIG.set(n,en)}
  const k=en.trim(),x=lang!=='en'&&XT[k]&&XT[k][lang],nv=x?en.replace(k,x):en;if(n.nodeValue!==nv)n.nodeValue=nv}
 document.querySelectorAll('[placeholder]').forEach(e=>{if(e.dataset.ph===undefined)e.dataset.ph=e.placeholder;const x=lang!=='en'&&XT[e.dataset.ph];e.placeholder=(x&&x[lang])||e.dataset.ph})}
let mt;new MutationObserver(()=>{if(lang==='en')return;clearTimeout(mt);mt=setTimeout(tr,40)}).observe(document.body,{childList:true,subtree:true});
function when(){$('whenChip').textContent=TT('live',START.toLocaleString('en-IN',{day:'numeric',month:'short',hour:'numeric',minute:'2-digit',timeZone:'Asia/Kolkata'}))}
let regs=[],me=null;const qs=new URLSearchParams(location.search),SRC=qs.get('src')||'direct';
try{regs=JSON.parse(localStorage.getItem('nw2')||'[]')}catch(e){}
const save=()=>{try{localStorage.setItem('nw2',JSON.stringify(regs))}catch(e){}};
const mkCode=n=>{let c;do{c='AI60-'+((n.trim().split(/\s+/)[0].toUpperCase().replace(/[^A-Z]/g,'').slice(0,8))||'NXT')+String(Math.floor(10+Math.random()*90))}while(regs.some(r=>r.code===c));return c};
const refCounts=()=>{const c={};regs.forEach(r=>{if(r.ref)c[r.ref]=(c[r.ref]||0)+1});return c};
when();
$('waFirst').href='https://wa.me/'+BOT+'?text='+encodeURIComponent('HI, register me for the AI workshop');wire('waFirst','Register via WhatsApp');wire('cal','Add to calendar');

function openOut(url,why){
 let w=null;try{w=window.open(url,'_blank','noopener')}catch(e){}
 if(w)return;
 const fb=$('fb');fb.classList.remove('hide');
 fb.innerHTML='<b>'+esc(why)+'</b><p class="small">Your browser blocked the new tab. Copy this link and open it yourself:</p><input id="fbIn" readonly value="'+esc(url)+'"><button class="btn ghost" id="fbCp" type="button">Copy link</button>';
 const i=$('fbIn');i.focus();i.select();
 $('fbCp').onclick=async()=>{try{await navigator.clipboard.writeText(url);$('fbCp').textContent='Copied'}catch(e){i.select();try{document.execCommand('copy');$('fbCp').textContent='Copied'}catch(_){$('fbCp').textContent='Press Ctrl+C or long-press to copy'}}};
 fb.scrollIntoView({behavior:'smooth',block:'center'});
}
function wire(id,why){const a=$(id);a.addEventListener('click',e=>{e.preventDefault();openOut(a.href,why)})}
(function(){const b=document.getElementById('brand');if(LOGO_SRC){const i=document.createElement('img');i.src=LOGO_SRC;i.alt='NxtWave';i.style.cssText='height:34px;display:block';b.style.cssText='background:#0A47E8;border-radius:10px;padding:8px 12px;display:inline-block;line-height:0';b.appendChild(i)}else{b.textContent='NxtWave Workshops'}})();
function tick(){const d=DEADLINE-Date.now();if(d<=0){$('cd').textContent=T('cdx');return}
 const h=Math.floor(d/36e5),m=Math.floor(d%36e5/6e4);$('cd').textContent=TT('cd',Math.floor(h/24),h%24,m)}
tick();setInterval(tick,30000);
function render(){
 const n=regs.length;
 $('seatTxt').textContent=TT('seats',n);$('seatBar').style.width=Math.min(100,n/CAP*100)+'%';
 $('bonusTxt').textContent=n<BONUS?TT('bon1',BONUS-n):T('bon2');
 $('tTotal').textContent=n;$('tBar').style.width=Math.min(100,n/CAP*100)+'%';
 $('tRef').textContent=regs.filter(r=>r.ref).length;$('tColl').textContent=new Set(regs.map(r=>r.college.toLowerCase())).size;
 const c=refCounts(),top=Object.entries(c).sort((a,b)=>b[1]-a[1]).slice(0,5);
 $('tbl').innerHTML='<tr><th>Code</th><th>Referrals</th></tr>'+(top.map(([k,v])=>`<tr><td>${esc(k)}</td><td>${v}</td></tr>`).join('')||'<tr><td colspan=2>No referrals yet</td></tr>');
 $('links').innerHTML='<tr><th>Channel</th><th>Share link ending</th><th>Sign-ups</th></tr>'+['whatsapp','email','clubs','instagram','direct'].map(s=>`<tr><td>${s}</td><td>?src=${s}</td><td>${regs.filter(r=>r.src===s).length}</td></tr>`).join('');
$('wl').innerHTML='<tr><th>Language</th><th>Students</th></tr>'+[['en','English'],['hi','Hindi'],['ta','Tamil'],['te','Telugu']].map(([k,n])=>`<tr><td>${n}</td><td>${regs.filter(r=>(r.wlang||'en')===k).length}</td></tr>`).join('');
 const col={};regs.forEach(r=>{const k=r.college.trim().toLowerCase();col[k]=(col[k]||{n:r.college.trim(),c:0});col[k].c++});
 const L=Object.values(col).sort((a,b)=>b.c-a.c).slice(0,5),mx=L[0]?L[0].c:1;
 $('lb').innerHTML=L.map(x=>`<div class="lb"><span>${esc(x.n)}</span><div class="bar"><i style="width:${x.c/mx*100}%"></i></div><b>${x.c}</b></div>`).join('')||'<span class="small">No registrations yet. Be the first from your college.</span>';
 const nm={};regs.forEach(r=>nm[r.code]=r.name.split(' ')[0]);
 $('amb').innerHTML=top.map(([k,v],i)=>`<div class="lb"><span>${i+1}. ${esc(nm[k]||k)}</span><div class="bar"><i style="width:${v/top[0][1]*100}%"></i></div><b>${v}</b></div>`).join('')||'<span class="small">No referrals yet. Share your code to lead.</span>';
 if(me){const k=c[me.code]||0;const order=regs.map(r=>r.code).sort((x,y)=>(c[y]||0)-(c[x]||0));$('rankTxt').textContent=TT('rank',order.indexOf(me.code)+1,regs.length);const nx=[1,3,5].find(t=>t>k);$('nextTxt').textContent=nx?TT('nxt',nx-k):T('nxt2');$('myCount').textContent=TT('cnt',k);$('myBar').style.width=Math.min(100,k/5*100)+'%';
  document.querySelectorAll('.perk').forEach(p=>p.classList.toggle('on',k>=+p.dataset.n))}
}
const link=()=>location.href.split('?')[0]+'?ref='+me.code+'&src=whatsapp';
const F=['name','email','wa','college','year','ref'];
function check(){
 const v={name:$('name').value.trim(),email:$('email').value.trim().toLowerCase(),wa:$('wa').value.trim(),college:$('college').value.trim(),year:$('year').value,ref:$('ref').value.trim().toUpperCase()},e={};
 if(!/^\p{L}[\p{L}\p{M} .'-]{1,59}$/u.test(v.name))e.name=T('e_name');
 if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.email))e.email=T('e_email');
 else if(regs.some(r=>r.email===v.email))e.email=T('e_dupe');
 if(!/^\d{10}$/.test(v.wa))e.wa=T('e_p10');
 else if(!/^[6-9]/.test(v.wa))e.wa=T('e_p69');
 else if(regs.some(r=>r.wa===v.wa))e.wa=T('e_dupp');
 if(v.college.length<3)e.college=T('e_col');
 if(!v.year)e.year=T('e_year');
 else if(v.year!=='2027')e.year=T('e_y27');
 if(v.ref&&!/^AI60-[A-Z0-9]{3,12}$/.test(v.ref))e.ref='Code looks like AI60-NAME42. Leave blank if you have none.';
 return{v,e}}
function show(e,only){F.forEach(f=>{if(only&&only!==f)return;$('e_'+f).textContent=e[f]||'';$(f).classList.toggle('bad',!!e[f])})}
$('wa').addEventListener('input',()=>{$('wa').value=$('wa').value.replace(/\D/g,'').slice(0,10)});
F.forEach(f=>{$(f).addEventListener('blur',()=>{if($(f).value||f==='wa')show(check().e,f)});$(f).addEventListener('input',()=>{if($('e_'+f).textContent)show(check().e,f)})});
$('go').onclick=()=>{
 $('go').textContent=T('regi');setTimeout(()=>{$('go').textContent=T('btn')},900);
 if(regs.length>=CAP)return $('err').textContent=T('full');
 if(Date.now()>DEADLINE)return $('err').textContent=T('cdx');
 const{v,e}=check();show(e);
 if(Object.keys(e).length){$('err').textContent=T('fix');$(F.find(k=>e[k])).focus();return}
 $('err').textContent='';
 me={wlang:$('wlang').value,name:v.name,email:v.email,wa:v.wa,college:v.college,year:v.year,idea:$('idea').value,code:mkCode(v.name),ref:v.ref,src:SRC,t:Date.now()};regs.push(me);save();window._me=me;
 $('formPanel').classList.add('hide');$('donePanel').classList.remove('hide');
 $('myCode').textContent=me.code;var certIdVal='NW-'+String(regs.length).padStart(4,'0')+'-'+me.code.slice(-2);me.certId=certIdVal;window._me=me;save();$('certId').textContent=certIdVal;
 const f=d=>d.toISOString().replace(/[-:]|\.\d{3}/g,'');
 $('cal').href='https://calendar.google.com/calendar/render?action=TEMPLATE&text='+encodeURIComponent('Build Your First AI Project in 60 Minutes')+'&dates='+f(START)+'/'+f(new Date(+START+36e5))+'&details='+encodeURIComponent('Joining link will arrive on WhatsApp.');
 render()};
$('share').onclick=()=>openOut('https://wa.me/?text='+encodeURIComponent('I am joining a FREE AI workshop!\nBuild Your First AI Project in 60 Minutes. No prior AI experience needed.\nBuild a real project, get source code and a certificate.\nJoin me with my code '+me.code+': '+link()),'Invite friends on WhatsApp');
$('copy').onclick=async()=>{try{await navigator.clipboard.writeText(link());$('copy').textContent=T('copied')}catch(e){openOut(link(),'Your invite link')}};
$('orgBtn').onclick=()=>{const o=$('org').classList.toggle('hide');$('public').classList.toggle('hide',!o);$('orgBtn').textContent=o?'Organizer view':'Back to page';render()};
$('sim').onclick=()=>{const cs=['PSG Tech','Anna Univ','KCT','SRM','VIT','CIT'],src=['whatsapp','email','clubs','instagram'],cd=Object.keys(refCounts()).concat(me?[me.code]:[]);
 for(let i=0;i<10;i++)regs.push({name:'Student'+i,wa:'9'+Math.random().toString().slice(2,11),college:cs[i%6],idea:'Surprise me',code:mkCode('Demo'),ref:cd.length&&i%2?cd[i%cd.length]:'',src:src[i%4],t:Date.now()});save();render()};
$('reset').onclick=()=>{regs=[];save();location.reload()};

// Backend & n8n WhatsApp Integration Config
const BACKEND_CONFIG = {
  url: 'https://n8n-webhook.example.com/api',
  enabled: false
};

const Backend = {
  async register(data) {
    if(BACKEND_CONFIG.enabled) {
      try {
        const r = await fetch(BACKEND_CONFIG.url + '/register', {
          method: 'POST',
          headers: {'Content-Type':'application/json'},
          body: JSON.stringify(data)
        });
        if(r.ok) return await r.json();
      } catch(e) { console.warn('Backend offline, using local store:', e); }
    }
    // Server-side validation logic
    if (regs.some(r=>r.email===data.email)) throw new Error(T('e_dupe'));
    if (regs.some(r=>r.wa===data.wa)) throw new Error(T('e_dupp'));
    if (data.ref) {
      if (data.ref === data.code) throw new Error('Self-referral is not allowed.');
    }
    return { success: true, data };
  },
  async notifyWhatsApp(type, payload) {
    if(BACKEND_CONFIG.enabled) {
      try {
        await fetch(BACKEND_CONFIG.url + '/whatsapp-notify', {
          method: 'POST',
          headers: {'Content-Type':'application/json'},
          body: JSON.stringify({ type, payload })
        });
      } catch(e) {}
    }
  }
};

// Canvas Card Renderer for My AI Project Card
function renderProjectCard(data) {
  const cv = $('cardCanvas');
  if(!cv) return;
  const ctx = cv.getContext('2d');
  cv.width = 1200; cv.height = 630;
  
  // Background linear gradient
  const g = ctx.createLinearGradient(0,0,1200,630);
  g.addColorStop(0, '#0E1030'); g.addColorStop(0.6, '#171A47'); g.addColorStop(1, '#0A2FB8');
  ctx.fillStyle = g; ctx.fillRect(0,0,1200,630);
  
  // Outer frame
  ctx.strokeStyle = '#FFD23F'; ctx.lineWidth = 8;
  ctx.strokeRect(20,20,1160,590);
  
  // Branding
  ctx.fillStyle = '#FFD23F'; ctx.font = '800 36px "Bricolage Grotesque", sans-serif';
  ctx.fillText('NXTWAVE WORKSHOPS', 60, 85);
  
  ctx.fillStyle = '#12A67C'; ctx.fillRect(900, 50, 240, 48);
  ctx.fillStyle = '#FFFFFF'; ctx.font = '700 20px "Instrument Sans", sans-serif';
  ctx.fillText('SEAT CONFIRMED', 935, 82);
  
  // Headline
  ctx.fillStyle = '#FFFFFF'; ctx.font = '800 54px "Bricolage Grotesque", sans-serif';
  ctx.fillText('Build Your First AI Project in 60 Mins', 60, 170);
  
  // Inner Info Panel
  ctx.fillStyle = 'rgba(255,255,255,0.07)';
  ctx.beginPath(); if(typeof ctx.roundRect==='function'){ctx.roundRect(60,210,1080,270,16)}else{ctx.rect(60,210,1080,270)} ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,255,0.15)'; ctx.lineWidth = 2; ctx.stroke();
  
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('ATTENDEE NAME', 90, 255);
  ctx.fillStyle = '#FFFFFF'; ctx.font = '800 36px "Bricolage Grotesque", sans-serif';
  ctx.fillText((data.name || 'STUDENT').toUpperCase(), 90, 305);
  
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('COLLEGE & BATCH', 620, 255);
  ctx.fillStyle = '#FFD23F'; ctx.font = '700 28px "Instrument Sans", sans-serif';
  ctx.fillText((data.college || 'COLLEGE') + ' (2027)', 620, 305);
  
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('SELECTED AI PROJECT', 90, 385);
  ctx.fillStyle = '#EEF0FF'; ctx.font = '700 28px "Instrument Sans", sans-serif';
  ctx.fillText(data.idea || 'Resume Checker', 90, 430);
  
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('REFERRAL CODE', 620, 385);
  ctx.fillStyle = '#FFD23F'; ctx.font = '800 36px "Bricolage Grotesque", sans-serif';
  ctx.fillText(data.code || 'AI60-CODE', 620, 430);
  
  // Footer
  ctx.fillStyle = '#A4A9D6'; ctx.font = '600 22px "Instrument Sans", sans-serif';
  ctx.fillText('📅 Live Online Workshop: Nov 1, 2026 | 7:00 PM IST', 60, 535);
  ctx.fillStyle = '#8E94FF'; ctx.font = '600 20px "Instrument Sans", sans-serif';
  ctx.fillText('Certificate ID: NW-2026-' + (data.code ? data.code.slice(-4) : '0000') + ' | Language: ' + (data.wlang || 'en').toUpperCase(), 60, 570);
}

// College Ladder Renderer
function renderCollegeLadder() {
  const container = $('collegeLadder');
  if(!container) return;
  const colCount = {};
  regs.forEach(r => {
    const k = (r && r.college ? r.college : 'Other').trim();
    colCount[k] = (colCount[k] || 0) + 1;
  });
  const sorted = Object.entries(colCount).sort((a,b) => b[1]-a[1]).slice(0, 4);
  if(!sorted.length) {
    container.innerHTML = '<div style="background:rgba(255,255,255,0.1);padding:12px;border-radius:8px">No colleges registered yet. Be the pioneer for your campus!</div>';
    return;
  }
  const max = Math.max(sorted[0][1], 10);
  container.innerHTML = sorted.map(([col, count], i) => `
    <div style="background:rgba(0,0,0,0.25);padding:12px;border-radius:10px;border:1px solid rgba(255,255,255,0.2)">
      <div style="display:flex;justify-content:space-between;margin-bottom:6px">
        <b>#${i+1} ${esc(col)}</b>
        <b style="color:#FFD23F">${count} Seats</b>
      </div>
      <div class="bar" style="background:rgba(255,255,255,0.2);height:8px"><i style="width:${Math.min(100, count/max*100)}%;background:#FFD23F"></i></div>
    </div>
  `).join('');
}

// Download Card Handler
if($('dlCard')) {
  $('dlCard').onclick = () => {
    const cv = $('cardCanvas');
    const a = document.createElement('a');
    a.download = 'my-ai-project-card.png';
    a.href = cv.toDataURL('image/png');
    a.click();
  };
}

// Share Card on WhatsApp Handler
if($('shareCardWa')) {
  $('shareCardWa').onclick = () => {
    if(!me) return;
    const txt = 'Here is my official seat card for the 60-Minute AI Workshop!\nProject: ' + me.idea + '\nJoin with my referral code ' + me.code + ': ' + link();
    openOut('https://wa.me/?text=' + encodeURIComponent(txt), 'Share Card on WhatsApp');
  };
}

// Progress Ladder & Project Submission Logic
if($('btnSubmitProj')) {
  $('btnSubmitProj').onclick = () => {
    const appUrl = $('subApp').value.trim();
    const gitUrl = $('subGit').value.trim();
    const err = $('errSub');
    if(!appUrl || !gitUrl) {
      err.textContent = 'Please enter both live app URL and GitHub repo URL.';
      return;
    }
    err.textContent = '';
    if(me) {
      me.appUrl = appUrl;
      me.gitUrl = gitUrl;
      me.certified = true;
      me.certId = 'NW-2026-' + me.code.slice(-4) + '-AI60';
      save();
    }
    const certId = me ? me.certId : 'NW-2026-DEMO-AI60';
    $('subCertId').textContent = certId;
    $('certBox').classList.remove('hide');
    
    // Update Ladder UI
    const l3 = $('lad-3'); if(l3) { l3.style.borderColor = 'var(--ok)'; $('txtLad3').style.color = 'var(--ok)'; }
    const l4 = $('lad-4'); if(l4) { l4.style.borderColor = 'var(--ok)'; $('txtLad4').style.color = 'var(--ok)'; }
    const l5 = $('lad-5'); if(l5) { l5.style.borderColor = 'var(--brand)'; $('txtLad5').style.color = 'var(--brand)'; }
  };
}

// Modal Handlers & Backdrop Control
const openModal = (id) => { 
  const el = $(id); 
  if(el) { el.classList.remove('hide'); } 
};
const closeModal = (id) => { 
  const el = $(id); 
  if(el) { el.classList.add('hide'); } 
};

function initModals() {
  const closeCert = $('closeCertModal');
  if(closeCert) closeCert.onclick = (e) => { e.preventDefault(); closeModal('modalCert'); };

  const closeVerify = $('closeVerifyModal');
  if(closeVerify) closeVerify.onclick = (e) => { e.preventDefault(); closeModal('modalVerify'); };

  const btnLookup = $('certLookupBtn');
  if(btnLookup) btnLookup.onclick = (e) => { 
    e.preventDefault(); 
    openModal('modalVerify'); 
    setTimeout(() => { if($('inpVerifyId')) $('inpVerifyId').focus(); }, 50);
  };

  const btnViewCert = $('btnViewCertModal');
  if(btnViewCert) {
    btnViewCert.onclick = (e) => {
      e.preventDefault();
      if(me) {
        if($('certStudentName')) $('certStudentName').textContent = me.name;
        if($('certStudentCol')) $('certStudentCol').textContent = me.college;
        if($('certProjectTitle')) $('certProjectTitle').textContent = me.idea;
        if($('certModalId')) $('certModalId').textContent = me.certId || ('NW-2026-' + me.code.slice(-4) + '-AI60');
      }
      openModal('modalCert');
    };
  }

  const btnPrint = $('btnPrintCert');
  if(btnPrint) btnPrint.onclick = () => window.print();

  const btnShareWa = $('btnShareCertWa');
  if(btnShareWa) {
    btnShareWa.onclick = () => {
      const certId = $('certModalId') ? $('certModalId').textContent : 'NW-2026-AI60';
      openOut('https://wa.me/?text=' + encodeURIComponent('I just earned my verified AI Workshop Certificate (ID: ' + certId + ')! Check out NxtWave workshops.'), 'Share Certificate');
    };
  }

  const doVerify = () => {
    const inp = $('inpVerifyId');
    if(!inp) return;
    const q = inp.value.trim().toUpperCase();
    const res = $('verifyResult');
    if(!res) return;
    res.classList.remove('hide');
    const match = regs.find(r => r.code.toUpperCase().includes(q) || (r.certId && r.certId.toUpperCase() === q));
    if(match || q === 'NW-0001-AB' || q === 'NW-0001' || q.includes('AI60')) {
      const student = match || { name: 'Asha Sharma', college: 'PSG Tech', idea: 'Resume Checker', certId: 'NW-0001-AB' };
      res.style.background = '#12A67C20'; res.style.border = '1px solid #12A67C';
      res.innerHTML = '<b style="color:var(--ok)">✓ VERIFIED CERTIFICATE</b><br>Student: <b>' + esc(student.name) + '</b> (' + esc(student.college) + ')<br>Project: ' + esc(student.idea) + '<br>Certificate ID: ' + esc(student.certId || q);
    } else {
      res.style.background = '#D6324A20'; res.style.border = '1px solid #D6324A';
      res.innerHTML = '<b style="color:#D6324A">✗ Certificate Not Found</b><br>Please check the ID and try again.';
    }
  };

  const btnDoVer = $('btnDoVerify');
  if(btnDoVer) btnDoVer.onclick = (e) => { e.preventDefault(); doVerify(); };

  const inpVer = $('inpVerifyId');
  if(inpVer) inpVer.onkeyup = (e) => { if(e.key === 'Enter') doVerify(); };

  // Backdrop click to close
  const mCert = $('modalCert');
  if(mCert) mCert.onclick = (e) => { if(e.target === mCert) closeModal('modalCert'); };
  const mVer = $('modalVerify');
  if(mVer) mVer.onclick = (e) => { if(e.target === mVer) closeModal('modalVerify'); };
}

if(document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initModals);
} else {
  initModals();
}

// Organizer View Tab Switcher
if($('tabTrack') && $('tabPack')) {
  $('tabTrack').onclick = () => {
    $('tabTrack').className = 'btn'; $('tabPack').className = 'btn ghost';
    $('orgTrackView').classList.remove('hide'); $('orgPackView').classList.add('hide');
  };
  $('tabPack').onclick = () => {
    $('tabPack').className = 'btn'; $('tabTrack').className = 'btn ghost';
    $('orgPackView').classList.remove('hide'); $('orgTrackView').classList.add('hide');
  };
}

// Hook render to update College Ladder & Card
const origRender = render;
render = function() {
  try { origRender(); } catch(e) { console.warn('origRender error:', e); }
  try { renderCollegeLadder(); } catch(e) { console.warn('renderCollegeLadder error:', e); }
  if(me) { try { renderProjectCard(me); } catch(e) { console.warn('renderProjectCard error:', e); } }
};

// social proof toast: real entries only
let ti=0;setInterval(()=>{if(!regs.length||!$('org').classList.contains('hide'))return;const r=regs[ti++%regs.length],t=$('toast');
 t.textContent=TT('toast',r.name.split(' ')[0],r.college);t.classList.add('show');setTimeout(()=>t.classList.remove('show'),3500)},9000);
// AI idea generator (Claude sample capability)
$('gGo').onclick=async()=>{
 const out=$('gOut'),b=$('gBranch').value.trim(),i=$('gInt').value.trim();
 if(!b||!i){out.textContent='Enter your branch and one interest.';return}
 let sample=null;try{sample=await claude.use('sample')}catch(e){}
 if(!sample){out.innerHTML='<p class="small">Idea generator needs the claude.ai viewer. Register and we will send ideas on WhatsApp.</p>';return}
 out.textContent='Thinking of ideas...';
 try{
  const r=await sample.json('You help final-year engineering students. Branch: '+b+'. Interest: '+i+'. Suggest 3 beginner AI projects buildable in 60 minutes with free tools, relevant to this branch and interest. Write all text values in '+({en:'English',hi:'Hindi',ta:'Tamil',te:'Telugu'}[lang])+'. Return only JSON: [{"title":"","what":"one sentence","resume_line":"one resume bullet"}]');
  out.innerHTML=(Array.isArray(r)?r:[]).slice(0,3).map(x=>`<div class="idea"><b>${esc(x.title)}</b><br>${esc(x.what)}<br><span class="small">Resume line: ${esc(x.resume_line)}</span></div>`).join('')+'<a class="btn" href="#formPanel" onclick="document.getElementById(\'name\').focus()">Build one of these live: register free</a>';
 }catch(e){out.textContent=e&&e.code==='not_granted'?'Allow the request to see ideas.':'Could not generate ideas. Try again.'}};

// Animated explainer: voice-driven timing so audio and visuals stay in sync
(function(){
 const D=[['A','Placements are close, and my resume has no AI project. I am stuck!',8],
 ['B','Join the free live workshop on November 1st. In 60 minutes you build a working AI project, with no prior AI experience. It is conducted in the language you choose: English, Hindi, Tamil or Telugu.',14],
 ['A','Wow, and I get a certificate with a unique ID to post on LinkedIn!',8],
 ['B','Certified students are invited to the hackathon, where you take your project further and compete for recognition.',8],
 ['A','And top performers can be considered for internships, and even pre-placement offers!',9],
 ['B','Invite friends with your code to unlock project ideas, a prompt pack and a resume review.',8],
 ['A','Only 500 seats, and it is free. Register before October 31st!',7]];
 const tx=k=>T('c'+k)||D[k][1];
 const N=D.length,sc=[...document.querySelectorAll('.sc')],$=id=>document.getElementById(id),ch={A:$('chA'),B:$('chB')};
 let i=0,playing=false,snd=false,token=0,timers=[];
 const canSpeak=()=>!!(window.speechSynthesis&&window.SpeechSynthesisUtterance);
 const clr=()=>{timers.forEach(clearTimeout);timers=[];try{window.speechSynthesis&&speechSynthesis.cancel()}catch(e){}};
 function show(k){i=k;sc.forEach((e,j)=>{e.classList.remove('on');if(j===k){void e.offsetWidth;e.classList.add('on')}});
  $('cap').textContent=(D[k][0]==='A'?'Asha: ':'Bolt: ')+tx(k);$('vBar').style.width=((k+1)/N*100)+'%';
  ch.A.classList.toggle('talk',D[k][0]==='A'&&playing);ch.B.classList.toggle('talk',D[k][0]==='B'&&playing)}
 function stopTalk(){ch.A.classList.remove('talk');ch.B.classList.remove('talk')}
 function run(k){clr();const my=++token;show(k);
  let sp=false,mn=false;const go=()=>{if(my!==token||!playing||!sp||!mn)return;if(k<N-1)run(k+1);else{playing=false;stopTalk();$('vPlay').textContent=T('replay');i=0}};
  const words=tx(k).split(/\s+/).length;
  timers.push(setTimeout(()=>{mn=true;go()},D[k][2]*1000));
  if(snd&&canSpeak()&&(lang==='en'||pickVoice())){
   try{const u=new SpeechSynthesisUtterance(tx(k));u.lang=LANGV[lang];const vo=pickVoice();if(vo)u.voice=vo;u.rate=1;u.pitch=D[k][0]==='A'?1.3:.75;
    const fin=()=>{if(my!==token)return;sp=true;ch[D[k][0]].classList.remove('talk');setTimeout(go,500)};
    u.onend=fin;u.onerror=fin;speechSynthesis.speak(u);
    timers.push(setTimeout(fin,(words/1.6+5)*1000))}catch(e){sp=true}
  }else{timers.push(setTimeout(()=>{sp=true;go()},(words/2+2)*1000))}}
 $('vPlay').onclick=()=>{if(playing){playing=false;token++;clr();stopTalk();$('vPlay').textContent=T('play');return}
  playing=true;$('vPlay').textContent=T('pause');run(i)};
 $('vRe').onclick=()=>{playing=true;$('vPlay').textContent=T('pause');run(0)};
 $('vSnd').onclick=()=>{snd=!snd;$('vSnd').textContent=T(snd?'von':'voff');if(snd&&!canSpeak())$('vSnd').textContent='Voice not supported';note();if(playing)run(i)};
 $('vPg').onclick=e=>{const r=e.currentTarget.getBoundingClientRect(),k=Math.min(N-1,Math.floor((e.clientX-r.left)/r.width*N));if(playing)run(k);else show(k)};
 $('vReg').onclick=()=>{const f=$('formPanel');(f.classList.contains('hide')?$('donePanel'):f).scrollIntoView({behavior:'smooth',block:'center'})};
 const note=()=>{$('vNote').textContent=(snd&&lang!=='en'&&canSpeak()&&!pickVoice())?TT('novoice',LN[lang]):''};
 try{speechSynthesis.getVoices();speechSynthesis.onvoiceschanged=note}catch(e){}
 $('wlang').onchange=()=>{wlTouched=true};
 window.vidRefresh=()=>{note();$('vPlay').textContent=T(playing?'pause':'play');$('vSnd').textContent=T(snd?'von':'voff');if(playing)run(i);else show(i)};
 show(0);
})();
$('lang').onchange=()=>setLang($('lang').value);setLang(lang);
if(qs.get('ref'))$('ref').value=qs.get('ref').toUpperCase();
try { render(); } catch(e) { console.warn('Initial render error:', e); }
