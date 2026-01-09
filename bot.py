from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)
import os

TOKEN = os.getenv("BOT_TOKEN")

def main_keyboard():
    return InlineKeyboardMarkup([[
        InlineKeyboardButton("🚆 تحديث قطار", callback_data="update_train")
    ]])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً!\nاضغط على الزر لتحديث موقع قطار.",
        reply_markup=main_keyboard()
    )

async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "update_train":
        await query.message.reply_text("✍️ اكتب رقم القطار:")

async def block_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type in ["group", "supergroup"]:
        try:
            await update.message.delete()
        except:
            pass

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(on_button))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, block_messages))

app.run_polling()
