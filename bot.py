import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

TOKEN = os.getenv("BOT_TOKEN")
SUPPORT_URL = "https://t.me/your_support_username"
CHANNEL_URL = "https://t.me/your_public_channel"


def get_main_menu():
    keyboard = [
        [InlineKeyboardButton("💬 ជំនួយអតិថិជន 24h", url=SUPPORT_URL)],
        [InlineKeyboardButton("📢 ព័ត៌មានផ្លូវការ SB24", url=CHANNEL_URL)],
        [InlineKeyboardButton("ℹ️ អំពីសេវាកម្ម", callback_data="about_service")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "🏆 **សូមស្វាគមន៍មកកាន់ SB24**\n\n"
        "សេវាកម្មផ្តល់ព័ត៌មាន និងជំនួយអតិថិជន 24 ម៉ោង "
        "ប្រកបដោយទំនុកចិត្ត និងសុវត្ថិភាព 100% ✅\n\n"
        "សូមជ្រើសរើសម៉ឺនុយខាងក្រោមដើម្បីទទួលបានជំនួយ៖"
    )
    await update.message.reply_text(
        welcome_text, reply_markup=get_main_menu(), parse_mode="Markdown"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "ℹ️ **មជ្ឈមណ្ឌលជំនួយ SB24**\n\n"
        "• ក្រុមការងារប្រចាំការ 24 ម៉ោងលើ 24 ម៉ោង\n"
        "• រក្សាការសម្ងាត់ និងសុវត្ថិភាពជូនអតិថិជន 100%\n"
        "• ចុចប៊ូតុងខាងក្រោមដើម្បីសន្ទនាផ្ទាល់ជាមួយភ្នាក់ងារ។"
    )
    await update.message.reply_text(
        help_text, reply_markup=get_main_menu(), parse_mode="Markdown"
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "about_service":
        text = (
            "📌 **អំពីសេវាកម្ម SB24**\n\n"
            "យើងផ្តល់សេវាឆ្លើយតបសំណួរ ផ្តល់ព័ត៌មានទូទៅ និងគាំទ្រសមាជិក "
            "គ្រប់ពេលវេលា 24h ដោយភាពរហ័ស និងទំនុកចិត្ត។"
        )
        await query.edit_message_text(
            text=text, reply_markup=get_main_menu(), parse_mode="Markdown"
        )


def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN environment variable is missing!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("SB24 Bot is running...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
