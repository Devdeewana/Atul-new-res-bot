# 📥 Atul New Res Bot (Restricted Content Saver)

Yeh ek powerful Telegram Bot hai jo public/private restricted channels se media save karta hai.

## ✨ Features
- User/Admin ke apne account se `/login` karke download karna.
- Premium System (50 files daily free limit).
- Batch processing (Max 5000 posts).
- Custom Captions (Replace, Delete, Footer, Above).
- Album support with custom caption.

## ⚙️ Environment Variables (Zaroori)
Deploy karne se pehle in variables ko set karein:
- `API_ID`: my.telegram.org se
- `API_HASH`: my.telegram.org se
- `BOT_TOKEN`: @BotFather se
- `SESSION_STRING`: (Optional) Owner account ka session (Agar aap chahte hain ki free users aapke account se download karein).
- `MONGO_URI`: MongoDB Atlas connection string.
- `OWNER_ID`: Aapki Telegram ID (Premium dene ke liye).
- `LOG_CHANNEL`: Private channel ID (Jahan files cache hongi). **Bot ko wahan Admin banayein.**

## 🚀 Deployment Steps (Koyeb / Railway / Render)
1. Is repository ko fork/clone karein.
2. Deployment platform par jayein aur GitHub repo connect karein.
3. Environment Variables section mein upar diye gaye saare variables add karein.
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `python bot.py` (Ya `Procfile` use karein).
6. MongoDB Atlas mein Network Access ko `0.0.0.0/0` par allow karein.

## 🛠️ Troubleshooting
- **Bot files save nahi kar raha?** Check karein ki Bot aur Userbot dono `LOG_CHANNEL` mein hain aur Bot Admin hai.
- **MongoDB Error?** Check karein `MONGO_URI` sahi hai aur IP whitelisted hai.
- **Login Fail?** Ensure karein ki aapne Country Code (`+91`) ke saath number daala hai.
