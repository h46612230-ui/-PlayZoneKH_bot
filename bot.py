import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

TOKEN = os.getenv("BOT_TOKEN")


def get_main_menu():
    keyboard = [
        [InlineKeyboardButton("ℹ️ អំពីសេវាកម្ម SB24", callback_data="about")],
        [InlineKeyboardButton("🕒 ម៉ោងធ្វើការ និងជំនួយ", callback_data="support")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🏆 **សូមស្វាគមន៍មកកាន់ SB24**\n\n"
        "សេវាកម្មផ្តល់ព័ត៌មាន និងជំនួយអតិថិជន 24 ម៉ោង "
        "ប្រកបដោយទំនុកចិត្ត និងសុវត្ថិភាព 100% ✅\n\n"
        "សូមជ្រើសរើសម៉ឺនុយខាងក្រោម៖"
    )
    await update.message.reply_text(text, reply_markup=get_main_menu(), parse_mode="Markdown")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "ℹ️ **ជំនួយ SB24**\n\n"
        "ក្រុមការងារប្រចាំការ 24 ម៉ោងលើ 24 ម៉ោង ដើម្បីផ្តល់ព័ត៌មាន "
        "និងជំនួយទូទៅជូនសមាជិកដោយសុវត្ថិភាព។"
    )
    await update.message.reply_text(text, reply_markup=get_main_menu(), parse_mode="Markdown")


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "about":
        text = (
            "📌 **អំពី SB24**\n\n"
            "សេវាកម្មគាំទ្រ និងផ្តល់ព័ត៌មាន 24h រហ័ស និងសុវត្ថិភាព 100% ✅"
        )
        await query.edit_message_text(text=text, reply_markup=get_main_menu(), parse_mode="Markdown")
    elif query.data == "support":
        text = (
            "🕒 **សេវាកម្ម 24 ម៉ោង**\n\n"
            "បើកដំណើរការជារៀងរាល់ថ្ងៃ 24/7 ជាមួយការរក្សាភាពឯកជនជូនអ្នកប្រើប្រាស់។"
        )
        await query.edit_message_text(text=text, reply_markup=get_main_menu(), parse_mode="Markdown")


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
