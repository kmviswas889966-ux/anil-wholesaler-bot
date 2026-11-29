from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "9047080180:AAGLKtf3OFgHxJL0Fg5r_0ccYTv9oDUxUaw"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📱 Welcome to Anil Wholesaler!\n\nSend /order to place an order."
    )

async def order(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📋 Please send:\n\nName:\nShop Name:\nPhone:\nModel:\nQuantity:"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("order", order))

print("Bot Running...")
app.run_polling()
