import os
import random
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Fetch the bot token from Railway Environment Variables
BOT_TOKEN = os.environ.get("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN environment variable is missing!")

bot = telebot.TeleBot(BOT_TOKEN)

# Replace these links with your actual landing page, channel, and support username
WEBSITE_URL = "https://your-official-website.com"
SUPPORT_URL = "https://t.me/YourSupportUsername"
CHANNEL_URL = "https://t.me/YourOfficialChannel"

# In-memory virtual point balances keyed by Telegram user_id
USER_BALANCES = {}
DEFAULT_BALANCE = 1000


# --- Virtual Balance & Mini-Game Logic ---

def get_balance(user_id: int) -> int:
    if user_id not in USER_BALANCES:
        USER_BALANCES[user_id] = DEFAULT_BALANCE
    return USER_BALANCES[user_id]


def set_balance(user_id: int, amount: int) -> int:
    USER_BALANCES[user_id] = max(0, amount)
    return USER_BALANCES[user_id]


def play_dice(user_id: int, stake: int, choice: str) -> str:
    balance = get_balance(user_id)
    if stake <= 0 or stake > balance:
        return f"សមតុល្យពិន្ទុមិនគ្រប់គ្រាន់។ ពិន្ទុបច្ចុប្បន្ន៖ **{balance}**"

    roll = random.randint(1, 6)
    is_high = roll >= 4
    won = (choice == "high" and is_high) or (choice == "low" and not is_high)

    if won:
        new_balance = set_balance(user_id, balance + stake)
        outcome = "ឈ្នះ"
        delta = f"+{stake}"
    else:
        new_balance = set_balance(user_id, balance - stake)
        outcome = "ចាញ់"
        delta = f"-{stake}"

    side_label = "ធំ (4-6)" if choice == "high" else "តូច (1-3)"
    return (
        f"🎲 **លទ្ធផលគ្រាប់ឡុកឡាក់៖ {roll}**\n"
        f"ជម្រើស៖ {side_label} | ប្រើពិន្ទុ៖ {stake}\n"
        f"ស្ថានភាព៖ **{outcome}** ({delta} ពិន្ទុ)\n"
        f"💰 ពិន្ទុសរុប៖ **{new_balance}**"
    )


def play_slots(user_id: int, stake: int) -> str:
    balance = get_balance(user_id)
    if stake <= 0 or stake > balance:
        return f"សមតុល្យពិន្ទុមិនគ្រប់គ្រាន់។ ពិន្ទុបច្ចុប្បន្ន៖ **{balance}**"

    symbols = ["🍒", "🍋", "🔔", "⭐", "💎"]
    reel = [random.choice(symbols) for _ in range(3)]
    display = " | ".join(reel)

    if reel[0] == reel[1] == reel[2]:
        payout = stake * 5
        new_balance = set_balance(user_id, balance + payout)
        status = f"🎉 **JACKPOT! ឈ្នះ +{payout} ពិន្ទុ**"
    elif reel[0] == reel[1] or reel[1] == reel[2] or reel[0] == reel[2]:
        payout = stake
        new_balance = set_balance(user_id, balance + payout)
        status = f"✨ **ឈ្នះពីរដូច! +{payout} ពិន្ទុ**"
    else:
        new_balance = set_balance(user_id, balance - stake)
        status = f"📉 **មិនទាន់ឈ្នះ! -{stake} ពិន្ទុ**"

    return (
        f"🎰 **[ {display} ]**\n"
        f"ប្រើពិន្ទុ៖ {stake}\n"
        f"{status}\n"
        f"💰 ពិន្ទុសរុប៖ **{new_balance}**"
    )


# --- Inline Keyboards ---

def get_main_keyboard() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardMarkup()
    keyboard.row(
        InlineKeyboardButton("🌐 ចូលទៅកាន់គេហទំព័រ (Official Site)", url=WEBSITE_URL)
    )
    keyboard.row(
        InlineKeyboardButton("🎮 លេងហ្គេមកម្សាន្ត (Mini-Games)", callback_data="open_games")
    )
    keyboard.row(
        InlineKeyboardButton("📢 ឆានែលផ្លូវការ", url=CHANNEL_URL),
        InlineKeyboardButton("💬 ផ្នែកបម្រើអតិថិជន", url=SUPPORT_URL),
    )
    keyboard.row(
        InlineKeyboardButton("ℹ️ អំពីពួកយើង (Info)", callback_data="about_info")
    )
    return keyboard


def get_game_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup()
    kb.row(
        InlineKeyboardButton("🎲 ឡុកឡាក់ តូច (100)", callback_data="game_dice_low_100"),
        InlineKeyboardButton("🎲 ឡុកឡាក់ ធំ (100)", callback_data="game_dice_high_100"),
    )
    kb.row(
        InlineKeyboardButton("🎰 បង្វិលស្លុត (100)", callback_data="game_slots_100"),
        InlineKeyboardButton("🔄 បញ្ចូលពិន្ទុគំរូ", callback_data="game_refill"),
    )
    kb.row(
        InlineKeyboardButton("⬅️ ត្រឡប់ទៅម៉ឺនុយដើម", callback_data="back_main")
    )
    return kb


# --- Command & Callback Handlers ---

def build_welcome_text(first_name: str) -> str:
    name = first_name or "មិត្តភក្តិ"
    return (
        f"សួស្តី **{name}**! 👋\n\n"
        "🏆 **សូមស្វាគមន៍មកកាន់មជ្ឈមណ្ឌលកម្សាន្ត និងកីឡា**\n\n"
        "នៅទីនេះ លោកអ្នកអាចតាមដានព័ត៌មានកីឡា និងចូលរួមកម្សាន្តជាមួយហ្គេមសម្បូរបែបប្រកបដោយសុវត្ថិភាព និងទំនុកចិត្តខ្ពស់។\n\n"
        "👇 សូមជ្រើសរើសម៉ឺនុយខាងក្រោមដើម្បីបន្ត៖"
    )


@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        build_welcome_text(message.from_user.first_name),
        parse_mode="Markdown",
        reply_markup=get_main_keyboard(),
    )


@bot.message_handler(commands=["game"])
def cmd_game(message):
    bal = get_balance(message.from_user.id)
    bot.send_message(
        message.chat.id,
        f"🎮 **ម៉ឺនុយហ្គេមកម្សាន្ត**\nពិន្ទុបច្ចុប្បន្នរបស់អ្នក៖ **{bal}**",
        parse_mode="Markdown",
        reply_markup=get_game_keyboard(),
    )


@bot.callback_query_handler(func=lambda call: call.data == "back_main")
def handle_back_main(call):
    bot.answer_callback_query(call.id)
    bot.edit_message_text(
        build_welcome_text(call.from_user.first_name),
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        parse_mode="Markdown",
        reply_markup=get_main_keyboard(),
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
    bot.edit_message_text(
        info_text,
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        parse_mode="Markdown",
        reply_markup=get_main_keyboard(),
    )


@bot.callback_query_handler(func=lambda call: call.data == "open_games")
def handle_open_games(call):
    bal = get_balance(call.from_user.id)
    bot.answer_callback_query(call.id)
    bot.edit_message_text(
        f"🎮 **ម៉ឺនុយហ្គេមកម្សាន្ត**\nពិន្ទុបច្ចុប្បន្នរបស់អ្នក៖ **{bal}**",
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        parse_mode="Markdown",
        reply_markup=get_game_keyboard(),
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("game_"))
def handle_game_callbacks(call):
    uid = call.from_user.id
    data = call.data

    if data == "game_refill":
        new_bal = set_balance(uid, DEFAULT_BALANCE)
        text = f"🔄 ពិន្ទុគំរូត្រូវបានកំណត់ឡើងវិញទៅ **{new_bal}** ពិន្ទុ។"
    elif data.startswith("game_dice_"):
        _, _, side, stake_str = data.split("_")
        text = play_dice(uid, int(stake_str), side)
    elif data.startswith("game_slots_"):
        _, _, stake_str = data.split("_")
        text = play_slots(uid, int(stake_str))
    else:
        text = "មុខងារមិនត្រឹមត្រូវ។"

    bot.answer_callback_query(call.id)
    bot.edit_message_text(
        text,
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        parse_mode="Markdown",
        reply_markup=get_game_keyboard(),
    )


if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling(skip_pending=True)
