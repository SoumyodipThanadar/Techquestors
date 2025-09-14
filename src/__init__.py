def generate_alert(prob, district, lang="en"):
    templates = {
        "en": "ALERT: High outbreak risk in {d}. Mobilize health team immediately!",
        "hi": "चेतावनी: {d} में रोग प्रकोप का उच्च जोखिम। तुरंत स्वास्थ्य टीम भेजें।",
        "bn": "সতর্কতা: {d} এলাকায় রোগ প্রাদুর্ভাবের উচ্চ ঝুঁকি। স্বাস্থ্য দল পাঠান।"
    }
    if prob > 0.6:
        return templates.get(lang, templates["en"]).format(d=district)
    return f"{district}: No major risk."
