import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("হ্যালো! Family Time Bot-এ আপনাকে স্বাগতম।")

if __name__ == '__main__':
    TOKEN = "8914293212:AAEtW-FxEuNB4W8pWmN0E4XHkD3U2mqvD8Q"
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("Bot is running...")
    app.run_polling()
