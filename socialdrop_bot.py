import yt_dlp
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
import os

TOKEN = "7610696445:AAG9l0EZGd7pp8-Hr3M4Vv8ElTUyRzWZkoQ"

# ---------- دالة /start ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [KeyboardButton("▶️ Start")],  # زر البداية
        [KeyboardButton("📥 تحميل")],
        [KeyboardButton("ℹ️ عن البوت"), KeyboardButton("🆘 المساعدة")]
    ]
    reply_markup = ReplyKeyboardMarkup(
        keyboard, resize_keyboard=True, one_time_keyboard=False
    )

    await update.message.reply_text(
        "👋 أهلاً بك!\n\n"
        "اضغط ▶️ Start للبدء أو استخدم الأزرار أسفل الشاشة.",
        reply_markup=reply_markup
    )

# ---------- التعامل مع الأزرار ----------
async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "▶️ Start":
        reply = "✅ البوت جاهز! ابعت رابط الفيديو أو الصورة من YouTube, TikTok, Instagram أو Facebook."
    elif text == "ℹ️ عن البوت":
        reply = (
            "🤖 هذا البوت وظيفته تبسيط حياتك!\n\n"
            "📥 يتيح لك تحميل الفيديوهات والصور مباشرة من المنصات الشهيرة:\n"
            "YouTube, TikTok, Instagram, Facebook.\n\n"
            "✨ ببساطة انسخ الرابط والصقه هنا، والبوت راح ينزلك المحتوى بجودة عالية."
        )
    elif text == "🆘 المساعدة":
        reply = (
            "🆘 المساعدة:\n"
            "1️⃣ انسخ رابط الفيديو/الصورة.\n"
            "2️⃣ الصقه هنا في المحادثة.\n"
            "3️⃣ استمتع بالمحتوى نازل عندك 🎉\n\n"
            "☎️ دعم أو تطوير: واتساب +972 51-264-3529"
        )
    elif text == "📥 تحميل":
        reply = "📥 ابعت رابط الفيديو أو الصورة هنا عشان أنزلك إياه."
    else:
        return await download_media(update, context)

    await update.message.reply_text(reply)

# ---------- دالة التحميل ----------
async def download_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    ydl_opts = {
        'outtmpl': 'downloads/%(title)s.%(ext)s',
        'format': 'best',
        'noplaylist': True,
        'quiet': True,
    }

    try:
        os.makedirs("downloads", exist_ok=True)
        await update.message.reply_text("⏳ جاري التحميل...")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        with open(filename, "rb") as f:
            if filename.endswith((".mp4", ".mkv", ".webm")):
                await update.message.reply_video(f)
            elif filename.endswith((".jpg", ".jpeg", ".png", ".webp")):
                await update.message.reply_photo(f)
            else:
                await update.message.reply_document(f)

        os.remove(filename)

    except Exception as e:
        await update.message.reply_text(f"❌ صار خطأ أثناء التحميل:\n{e}")

# ---------- تشغيل البوت ----------
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_buttons))

    print("✅ البوت شغال ...")
    app.run_polling()

if __name__ == "__main__":
    main()
