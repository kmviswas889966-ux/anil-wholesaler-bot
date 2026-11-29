import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("TOKEN")

ADMIN_ID = 7942749960


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        ["🛒 Place Order"],
        ["💰 Today's Prices"],
        ["☎ Contact"],
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "📱 Welcome to Anil Wholesaler\n\n"
        "Choose an option:",
        reply_markup=reply_markup
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if text == "💰 Today's Prices":

        await update.message.reply_text(
            "📱 TODAY'S WHOLESALE PRICES\n\n"
            "✅ Vivo T5x 6GB/128GB - ₹24,500\n"
            "✅ Vivo T5x 8GB/128GB - ₹25,500"
        )

    elif text == "☎ Contact":

        await update.message.reply_text(
            "📞 Anil Wholesaler\n\n"
            "Mobile: 9951905250"
        )

    elif text == "🛒 Place Order":

        await update.message.reply_text(
            "📋 ORDER FORM\n\n"
            "Name:\n"
            "Shop Name:\n"
            "Phone:\n"
            "Products:\n"
            "Address:"
        )

    else:

        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"🔔 NEW ORDER\n\n{text}"
        )

        await update.message.reply_text(
            "✅ Order received.\n\n"
            "Contact: 9951905250"
        )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        handle_message
    )
)

print("Bot is running...")

app.run_polling()
