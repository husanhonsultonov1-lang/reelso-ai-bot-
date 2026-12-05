
import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")

keyboard = ReplyKeyboardMarkup(
    [
        ["🎨 Multfilm video", "🎬 Realistik video"],
        ["🖼 Rasmdan video", "📁 Videolarim"],
    ],
    resize_keyboard=True
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["waiting"] = False
    await update.message.reply_text(
        "Salom! Men REELSO AI botman 🤖\n"
        "Qanday video yaratmoqchisiz?",
        reply_markup=keyboard
    )

async def message_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    text = update.message.text

    if text == "🎨 Multfilm video":
        context.user_data["waiting"] = True
        await update.message.reply_text(
            "Multfilm uchun mavzu yoki matn yuboring."
        )

    elif text == "🎬 Realistik video":
        context.user_data["waiting"] = True
        await update.message.reply_text(
            "Realistik video uchun mavzu yuboring."
        )

    elif text == "🖼 Rasmdan video":
        await update.message.reply_text(
            "Rasm yuborish funksiyasini keyingi bosqichda ulaymiz."
        )

    elif text == "📁 Videolarim":
        await update.message.reply_text(
            "Hozircha saqlangan videolar yo‘q."
        )

    elif context.user_data.get("waiting"):
        context.user_data["waiting"] = False
        await update.message.reply_text(
            "Mavzu qabul qilindi! ✅\n"
            "AI video yaratish xizmatini keyingi bosqichda ulaymiz."
        )

    else:
        await update.message.reply_text(
            "Menyudan kerakli bo‘limni tanlang."
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN sozlanmagan!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler)
    )
    app.run_polling()

if __name__ == "__main__":
    main()
  
