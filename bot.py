import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# Get Bot Token from Railway Environment Variables
TOKEN = os.getenv("BOT_TOKEN")

# Replace these links with your actual WebApp / Channel / Support links
GAME_PORTAL_URL = "https://t.me/your_channel_or_webapp"
SUPPORT_URL = "https://t.me/your_support_username"


def get_main_menu():
    keyboard = [
        [InlineKeyboardButton("🎮 ចូលលេងកម្សាន្ត (Play Games)", url=GAME_PORTAL_URL)],
        [
            InlineKeyboardButton("🎁 ប្រូម៉ូសិនប្រចាំថ្ងៃ", callback_data="promo"),
            InlineKeyboardButton("📖 របៀបលេង", callback_data="guide"),
        ],
        [InlineKeyboardButton("💬 ទំនាក់ទំនងសេវាកម្ម 24h", url=SUPPORT_URL)],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "🏆 **សូមស្វាគមន៍មកកាន់ SB24** 🏆\n\n"
        "មជ្ឈមណ្ឌលកម្សាន្តអនឡាញឈានមុខគេ ផ្តល់ជូននូវហ្គេមសម្បូរបែប "
        "រហ័សទាន់ចិត្ត ជាមួយសេវាកម្មបម្រើអតិថិជន 24 ម៉ោង ប្រកបដោយទំនុកចិត្ត និងសុវត្ថិភាព 100% ✅\n\n"
        "👇 សូមជ្រើសរើសម៉ឺនុយខាងក្រោមដើម្បីចាប់ផ្តើម៖"
    )
    await update.message.reply_text(
        welcome_text, reply_markup=get_main_menu(), parse_mode="Markdown"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "ℹ️ **ព័ត៌មានជំនួយ SB24**\n\n"
        "• ប្រព័ន្ធដំណើរការស្វ័យប្រវត្តិ 24/7\n"
        "• ធានាសុវត្ថិភាពទិន្នន័យសមាជិក 100%\n"
        "• ត្រូវការជំនួយបន្ថែម សូមចុចប៊ូតុងទំនាក់ទំនងខាងក្រោម។"
    )
    await update.message.reply_text(
        help_text, reply_markup=get_main_menu(), parse_mode="Markdown"
    )


async def promo_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    promo_text = (
        "🎁 **កម្មវិធីពិសេសសម្រាប់សមាជិក SB24**\n\n"
        "✨ ស្វាគមន៍សមាជិកថ្មី ទទួលបានកាដូពិសេសភ្លាមៗ\n"
        "✨ រង្វាន់លើកទឹកចិត្តប្រចាំថ្ងៃសម្រាប់សមាជិកសកម្ម\n\n"
        "ទាក់ទងក្រុមការងារ 24h ដើម្បីទទួលយកសិទ្ធិពិសេសនេះ!"
    )
    await update.message.reply_text(
        promo_text, reply_markup=get_main_menu(), parse_mode="Markdown"
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "promo":
        text = (
            "🎁 **ប្រូម៉ូសិនប្រចាំថ្ងៃ SB24**\n\n"
            "• ផ្តល់ជូនប្រាក់រង្វាន់បន្ថែមសម្រាប់សមាជិកថ្មី\n"
            "• ការបង្វិលជូនវិញប្រចាំសប្តាហ៍\n"
            "សូមទាក់ទងផ្នែកសេវាកម្ម 24h ដើម្បីសាកសួរព័ត៌មានលម្អិត។"
        )
        await query.edit_message_text(
            text=text, reply_markup=get_main_menu(), parse_mode="Markdown"
        )
    elif query.data == "guide":
        text = (
            "📖 **របៀបចាប់ផ្តើមប្រើប្រាស់**\n\n"
            "1️⃣ ចុចប៊ូតុង **ចូលលេងកម្សាន្ត**\n"
            "2️⃣ ជ្រើសរើសប្រភេទហ្គេមដែលអ្នកពេញចិត្ត\n"
            "3️⃣ ទាក់ទងក្រុមការងារ 24h ប្រសិនបើមានចម្ងល់ផ្សេងៗ។"
        )
        await query.edit_message_text(
            text=text, reply_markup=get_main_menu(), parse_mode="Markdown"
        )


def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN environment variable is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("promo", promo_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("SB24 Bot is running...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
