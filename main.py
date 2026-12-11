
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = (
        "🚆 POYEZD BILET BOT\n\n"
        "Yo'nalishlar:\n"
        "1. Hazorasp → Toshkent\n"
        "2. Toshkent → Hazorasp\n\n"
        "Kuzatuv muddati: 30 kun\n\n"
        "Hozircha bot sozlash rejimida."
    )
    await update.message.reply_text(keyboard)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bot Hazorasp va Toshkent yo'nalishlarini kuzatish uchun yaratilmoqda."
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN sozlanmagan")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.run_polling()

if __name__ == "__main__":
    main()

