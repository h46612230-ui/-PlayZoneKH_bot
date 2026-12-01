import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Fetch the bot token from Railway Environment Variables
BOT_TOKEN = os.environ.get("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN environment variable is missing!")

bot = telebot.TeleBot(BOT_TOKEN)

# Replace these links with your actual landing page and support username
WEBSITE_URL = "https://your-official-website.com"
SUPPORT_URL = "https://t.me/YourSupportUsername"
CHANNEL_URL = "https://t.me/YourOfficialChannel"

def get_main_keyboard():
    keyboard = InlineKeyboardMarkup()
    keyboard.row(
        InlineKeyboardButton("🌐 ចូលទៅកាន់គេហទំព័រ (Official Site)", url=WEBSITE_URL)
    )
    keyboard.row(
        InlineKeyboardButton("📢 ឆានែលផ្លូវការ", url=CHANNEL_URL),
        InlineKeyboardButton("💬 ផ្នែកបម្រើអតិថិជន", url=SUPPORT_URL)
    )
    keyboard.row(
        InlineKeyboardButton("ℹ️ អំពីពួកយើង (Info)", callback_data="about_info")
    )
    return keyboard

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_name = message.from_user.first_name or "មិត្តភក្តិ"
    welcome_text = (
        f"សួស្តី **{user_name}**! 👋\n\n"
        "🏆 **សូមស្វាគមន៍មកកាន់មជ្ឈមណ្ឌលកម្សាន្ត និងកីឡា**\n\n"
        "នៅទីនេះ លោកអ្នកអាចតាមដានព័ត៌មានកីឡា និងចូលរួមកម្សាន្តជាមួយហ្គេមសម្បូរបែបប្រកបដោយសុវត្ថិភាព និងទំនុកចិត្តខ្ពស់។\n\n"
        "👇 សូមជ្រើសរើសម៉ឺនុយខាងក្រោមដើម្បីបន្ត៖"
    )
    bot.send_message(
        message.chat.id,
        welcome_text,
        parse_mode="Markdown",
        reply_markup=get_main_keyboard()
    )

@bot.callback_query_handler(func=lambda call: call.data == "about_info")
def handle_info(call):
    info_text = (
        "📌 **ព័ត៌មានបន្ថែម**\n\n"
        "✅ ប្រព័ន្ធដំណើរការរហ័ស ២៤/៧\n"
        "✅ មានក្រុមការងាររង់ចាំជួយដោះស្រាយគ្រប់ពេលវេលា\n"
        "✅ គ្រប់គ្រងដោយស្តង់ដារ និងឯកជនភាពខ្ពស់\n\n"
        "សម្រាប់ចម្ងល់ផ្សេងៗ សូមទាក់ទងមកកាន់ផ្នែកបម្រើអតិថិជនរបស់យើង។"
    )
    bot.answer_callback_query(call.id)
    bot.send_message(
        call.message.chat.id,
        info_text,
        parse_mode="Markdown",
        reply_markup=get_main_keyboard()
    )

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling(skip_pending=True)
