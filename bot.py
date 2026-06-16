from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import os

TOKEN = os.getenv("BOT_TOKEN")

async def send_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "https://t.me/+3g-bpwuGxYE2MjMy"
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, send_link))
app.run_polling()
