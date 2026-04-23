from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# =========================
# BOT TOKEN (PUT YOUR OWN)
# =========================
TOKEN = "8780686118:AAFKOJ_-qSjSkm29NfQ0J2yR3SAwSCR9rQY"

# =========================
# START COMMAND
# =========================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Bot is alive!\nSend me any message and I will reply instantly ⚡"
    )

# =========================
# NORMAL CHAT REPLY
# =========================
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text.lower()

    # 😂 prank trigger
    if "prank" in user_text:
        await update.message.reply_text("😏 This is a prank mode activated...")
        await update.message.reply_text("👑 King loves you Victoriaa ❤️")
        return

    # default fast reply
    await update.message.reply_text(f"⚡ You said: {update.message.text}")

# =========================
# VOICE NOTE FEATURE (SIMPLE)
# =========================
async def voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🎤 Voice feature received but not fully enabled yet.")

# =========================
# MAIN FUNCTION
# =========================
def main():
    app = Application.builder().token(TOKEN).build()

    # handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.VOICE, voice))

    print("Bot is running...")

    app.run_polling(
        drop_pending_updates=True  # helps prevent lag/spam issues
    )

# =========================
# RUN BOT
# =========================
if __name__ == "__main__":
    main()
