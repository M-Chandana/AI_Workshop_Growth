import sys, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== ENHANCING AI-WORKSHOP-V2.HTML ===")

# 1. Update Backend object with Rate Limiter, Fake-Referral Checks & Multilingual WhatsApp Payload Builder
old_backend = """const Backend = {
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
};"""

new_backend = """const rateLimitStore = [];

const Backend = {
  async register(data) {
    // Rate limiting check (max 3 submissions per minute per device)
    const now = Date.now();
    const recent = rateLimitStore.filter(t => now - t < 60000);
    if(recent.length >= 3) {
      throw new Error('Rate limit exceeded. Please wait 60 seconds before trying again.');
    }
    rateLimitStore.push(now);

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

    // Server-side / backend simulation validation logic
    if (regs.some(r=>r.email===data.email)) throw new Error(T('e_dupe') || 'This email is already registered.');
    if (regs.some(r=>r.wa===data.wa)) throw new Error(T('e_dupp') || 'This mobile number is already registered.');
    if (data.ref) {
      if (data.ref === data.code) throw new Error('Self-referral is not allowed.');
      // Check if referral code exists in registrations or valid format
      const validRef = regs.some(r=>r.code===data.ref) || data.ref.startsWith('AI60-');
      if (!validRef) {
        console.warn('Invalid referral code provided:', data.ref);
      }
    }
    return { success: true, data };
  },

  async notifyWhatsApp(type, payload) {
    // Multilingual WhatsApp reminder payload builder (wlang: en, hi, ta, te)
    const wlang = payload.wlang || lang || 'en';
    const templates = {
      en: {
        confirmation: `Hi ${payload.name}! You are confirmed for "Build Your First AI Project in 60 Minutes" on 1 Nov 2026, 7 PM IST. Unique Referral Code: ${payload.referral_code}. Share link: ${payload.share_url}`,
        '24h': `REMINDER (24h): Hi ${payload.name}, your live AI workshop is tomorrow at 7 PM IST! Get ready with your laptop. Join link: https://my-ai-project.vercel.app`,
        '1h': `REMINDER (1h): Hi ${payload.name}, workshop starts in 1 HOUR at 7 PM IST! Join here: https://my-ai-project.vercel.app`,
        '10min': `FINAL CALL (10m): Hi ${payload.name}, we are LIVE now! Click to join: https://my-ai-project.vercel.app`
      },
      hi: {
        confirmation: `नमस्ते ${payload.name}! "60 मिनट में अपना पहला AI प्रोजेक्ट बनाएँ" वर्कशॉप के लिए आपका रजिस्ट्रेशन कन्फर्म हो गया है (1 Nov 2026, 7 PM IST)। आपका रेफरल कोड: ${payload.referral_code}`,
        '24h': `रिमाइंडर (24 घंटे): नमस्ते ${payload.name}, आपकी लाइव AI वर्कशॉप कल शाम 7 बजे शुरू होगी! जॉइन करें: https://my-ai-project.vercel.app`,
        '1h': `रिमाइंडर (1 घंटा): नमस्ते ${payload.name}, वर्कशॉप 1 घंटे में 7 बजे शुरू होगी! जॉइन करें: https://my-ai-project.vercel.app`,
        '10min': `फाइनल कॉल (10 मिनट): नमस्ते ${payload.name}, हम लाइव आ चुके हैं! तुरंत जुड़ें: https://my-ai-project.vercel.app`
      },
      ta: {
        confirmation: `வணக்கம் ${payload.name}! "60 நிமிடங்களில் உங்கள் முதல் AI திட்டம்" நேரலை பயிலரங்கில் உங்கள் பதிவு உறுதி செய்யப்பட்டது (1 Nov 2026, 7 PM IST). உங்கள் பரிந்துரை குறியீடு: ${payload.referral_code}`,
        '24h': `நினைவூட்டல் (24 மணி): வணக்கம் ${payload.name}, உங்கள் நேரலை பயிலரங்கு நாளை மாலை 7 மணிக்குத் தொடங்குகிறது! இணையுங்கள்: https://my-ai-project.vercel.app`,
        '1h': `நினைவூட்டல் (1 மணி): வணக்கம் ${payload.name}, பயிலரங்கு 1 மணி நேரத்தில் தொடங்கும்! இணையுங்கள்: https://my-ai-project.vercel.app`,
        '10min': `இறுதி அழைப்பு (10 நிமி): வணக்கம் ${payload.name}, நேரலை தொடங்கிவிட்டது! உடனே இணையுங்கள்: https://my-ai-project.vercel.app`
      },
      te: {
        confirmation: `నమస్కారం ${payload.name}! "60 నిమిషాల్లో మీ మొదటి AI ప్రాజెక్ట్" లైవ్ వర్క్‌షాప్ రిజిస్ట్రేషన్ ఖరారైంది (1 Nov 2026, 7 PM IST). మీ రెఫరల్ కోడ్: ${payload.referral_code}`,
        '24h': `రిమైండర్ (24 గంటలు): నమస్కారం ${payload.name}, మీ లైవ్ AI వర్క్‌షాప్ రేపు సాయంత్రం 7 గంటలకు ప్రారంభమవుతుంది! జాయిన్ అవ్వండి: https://my-ai-project.vercel.app`,
        '1h': `రిమైండర్ (1 గంట): నమస్కారం ${payload.name}, వర్క్‌షాప్ 1 గంటలో ప్రారంభమవుతుంది! జాయిన్ అవ్వండి: https://my-ai-project.vercel.app`,
        '10min': `ఫైనల్ కాల్ (10 నిమిషాలు): నమస్కారం ${payload.name}, మేము లైవ్‌లో ఉన్నాము! వెంటనే జాయిన్ అవ్వండి: https://my-ai-project.vercel.app`
      }
    };

    const langTpl = templates[wlang] || templates.en;
    const messageText = langTpl[type] || langTpl.confirmation;

    const fullPayload = {
      type,
      wlang,
      student_name: payload.name,
      student_phone: payload.wa,
      student_email: payload.email,
      referral_code: payload.referral_code,
      message_text: messageText,
      timestamp: new Date().toISOString()
    };

    console.log(`[n8n WhatsApp Webhook ${type.toUpperCase()}]`, fullPayload);

    if(BACKEND_CONFIG.enabled) {
      try {
        await fetch(BACKEND_CONFIG.url + '/whatsapp-notify', {
          method: 'POST',
          headers: {'Content-Type':'application/json'},
          body: JSON.stringify(fullPayload)
        });
      } catch(e) { console.warn('n8n webhook offline, logged payload to console'); }
    }
    return fullPayload;
  }
};"""

if old_backend in html:
    html = html.replace(old_backend, new_backend)
    print("✓ Successfully upgraded Backend object!")
else:
    print("⚠️ Could not find exact old_backend string, doing regex replacement...")
    html = re.sub(r'const Backend\s*=\s*\{[\s\S]*?\n\};', new_backend, html, count=1)
    print("✓ Backend regex replacement complete!")

with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved updated ai-workshop-v2.html")

