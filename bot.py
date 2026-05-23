"""
1WIN Signal Bot — визуальный демо-бот для Telegram.
Генерирует красивые «сигналы» с анимацией и оформлением.
Бот НЕ является рабочим аналитическим инструментом.
"""

import asyncio
import random
import logging
from datetime import datetime

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardMarkup,
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
from telegram.constants import ParseMode

import os

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ──────────────── Конфиг ────────────────

BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# ──────────────── Игровые данные ────────────────

GAMES = {
    "lucky_jet": {
        "name": "🚀 Lucky Jet",
        "emoji": "🚀",
        "coefficients": [1.2, 1.5, 1.8, 2.0, 2.3, 2.7, 3.0, 3.5, 4.0, 5.0, 7.0, 10.0],
    },
    "aviator": {
        "name": "✈️ Aviator",
        "emoji": "✈️",
        "coefficients": [1.3, 1.6, 1.9, 2.1, 2.5, 2.8, 3.2, 3.8, 4.5, 6.0, 8.0, 12.0],
    },
    "mines": {
        "name": "💣 Mines",
        "emoji": "💣",
        "stars": [1, 2, 3, 4, 5],
        "mines_count": [1, 3, 5, 7, 10],
    },
    "coinflip": {
        "name": "🪙 Coin Flip",
        "emoji": "🪙",
        "sides": ["ОРЁЛ 🦅", "РЕШКА 👑"],
    },
    "towers": {
        "name": "🗼 Towers",
        "emoji": "🗼",
        "difficulty": ["Easy", "Medium", "Hard"],
    },
}

SIGNAL_ACCURACY = [87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97]

# ──────────────── Генераторы сигналов ────────────────


def _progress_bar(percent: int) -> str:
    filled = round(percent / 10)
    empty = 10 - filled
    return "▓" * filled + "░" * empty


def generate_lucky_jet_signal() -> str:
    coeff = random.choice(GAMES["lucky_jet"]["coefficients"])
    accuracy = random.choice(SIGNAL_ACCURACY)
    bar = _progress_bar(accuracy)

    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃   🚀 *LUCKY JET*   ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"🎯 *Коэффициент:* `x{coeff}`\n"
        f"📊 *Точность:* {accuracy}%\n"
        f"┃ {bar} ┃\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Сделайте ставку и заберите на указанном коэффициенте_"
    )


def generate_aviator_signal() -> str:
    coeff = random.choice(GAMES["aviator"]["coefficients"])
    accuracy = random.choice(SIGNAL_ACCURACY)
    bar = _progress_bar(accuracy)

    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃    ✈️ *AVIATOR*     ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"🎯 *Забрать на:* `x{coeff}`\n"
        f"📊 *Точность:* {accuracy}%\n"
        f"┃ {bar} ┃\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Ставьте и забирайте при достижении коэффициента_"
    )


def generate_mines_signal() -> str:
    stars = random.choice(GAMES["mines"]["stars"])
    mines = random.choice(GAMES["mines"]["mines_count"])
    accuracy = random.choice(SIGNAL_ACCURACY)
    bar = _progress_bar(accuracy)

    grid_size = 5
    grid = [["⬛"] * grid_size for _ in range(grid_size)]
    safe_cells = random.sample(
        [(r, c) for r in range(grid_size) for c in range(grid_size)],
        k=random.randint(3, 8),
    )
    for r, c in safe_cells:
        grid[r][c] = "⭐"

    grid_str = "\n".join("  ".join(row) for row in grid)

    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃     💣 *MINES*      ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"💣 *Кол-во мин:* `{mines}`\n"
        f"⭐ *Звёзд:* `{stars}`\n"
        f"📊 *Точность:* {accuracy}%\n"
        f"┃ {bar} ┃\n\n"
        f"🗺 *Карта:*\n\n{grid_str}\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Нажимайте только на отмеченные клетки_ ⭐"
    )


def generate_coinflip_signal() -> str:
    side = random.choice(GAMES["coinflip"]["sides"])
    accuracy = random.choice(SIGNAL_ACCURACY)
    bar = _progress_bar(accuracy)

    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃   🪙 *COIN FLIP*    ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"🎯 *Ставить на:* `{side}`\n"
        f"📊 *Точность:* {accuracy}%\n"
        f"┃ {bar} ┃\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Следуйте сигналу для выигрыша_"
    )


def generate_towers_signal() -> str:
    difficulty = random.choice(GAMES["towers"]["difficulty"])
    accuracy = random.choice(SIGNAL_ACCURACY)
    bar = _progress_bar(accuracy)

    rows = random.randint(4, 7)
    cols = 3
    tower_grid = []
    for _ in range(rows):
        row = ["❌"] * cols
        safe_col = random.randint(0, cols - 1)
        row[safe_col] = "✅"
        tower_grid.append(row)

    tower_str = "\n".join(
        f"  Этаж {i + 1}:  " + "  ".join(row)
        for i, row in enumerate(reversed(tower_grid))
    )

    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃    🗼 *TOWERS*      ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"⚙️ *Сложность:* `{difficulty}`\n"
        f"📊 *Точность:* {accuracy}%\n"
        f"┃ {bar} ┃\n\n"
        f"🗺 *Путь:*\n\n{tower_str}\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Нажимайте только на_ ✅"
    )


SIGNAL_GENERATORS = {
    "lucky_jet": generate_lucky_jet_signal,
    "aviator": generate_aviator_signal,
    "mines": generate_mines_signal,
    "coinflip": generate_coinflip_signal,
    "towers": generate_towers_signal,
}

# ──────────────── Анимация загрузки ────────────────


async def send_loading_animation(update: Update, game_name: str) -> None:
    """Отправляет анимацию «анализа» перед выдачей сигнала."""
    frames = [
        f"🔄 *Анализ {game_name}...*\n\n⏳ Подключение к серверу...",
        f"🔄 *Анализ {game_name}...*\n\n📡 Получение данных...\n{'▓' * 3}{'░' * 7}",
        f"🔄 *Анализ {game_name}...*\n\n🧮 Обработка алгоритмом...\n{'▓' * 6}{'░' * 4}",
        f"🔄 *Анализ {game_name}...*\n\n🔐 Формирование сигнала...\n{'▓' * 9}{'░' * 1}",
    ]

    msg = await update.callback_query.message.reply_text(
        frames[0], parse_mode=ParseMode.MARKDOWN
    )

    for frame in frames[1:]:
        await asyncio.sleep(1.0)
        await msg.edit_text(frame, parse_mode=ParseMode.MARKDOWN)

    await asyncio.sleep(0.8)
    await msg.delete()


# ──────────────── Хендлеры ────────────────


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Приветственное сообщение с главным меню."""
    user = update.effective_user
    welcome = (
        "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃  🎰 *1WIN SIGNAL BOT* 🎰  ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"👋 Привет, *{user.first_name}*!\n\n"
        "🤖 Я — бот-помощник для получения\n"
        "сигналов на игры *1WIN*.\n\n"
        "📊 *Точность сигналов:* до 97%\n"
        "🔄 *Обновление:* каждые 30 сек\n"
        "👥 *Онлайн:* {online} пользователей\n\n"
        "⬇️ *Выберите игру для получения сигнала:*"
    ).format(online=random.randint(1200, 5800))

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("🚀 Lucky Jet", callback_data="signal_lucky_jet"),
                InlineKeyboardButton("✈️ Aviator", callback_data="signal_aviator"),
            ],
            [
                InlineKeyboardButton("💣 Mines", callback_data="signal_mines"),
                InlineKeyboardButton("🪙 Coin Flip", callback_data="signal_coinflip"),
            ],
            [
                InlineKeyboardButton("🗼 Towers", callback_data="signal_towers"),
            ],
            [
                InlineKeyboardButton("📊 Статистика", callback_data="stats"),
                InlineKeyboardButton("ℹ️ Информация", callback_data="info"),
            ],
        ]
    )

    await update.message.reply_text(
        welcome, parse_mode=ParseMode.MARKDOWN, reply_markup=keyboard
    )


async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка нажатий на кнопки."""
    query = update.callback_query
    await query.answer()
    data = query.data

    if data.startswith("signal_"):
        game_key = data.replace("signal_", "")
        if game_key in SIGNAL_GENERATORS:
            game_info = GAMES[game_key]
            await send_loading_animation(update, game_info["name"])

            signal_text = SIGNAL_GENERATORS[game_key]()

            keyboard = InlineKeyboardMarkup(
                [
                    [
                        InlineKeyboardButton(
                            "🔄 Новый сигнал",
                            callback_data=f"signal_{game_key}",
                        ),
                    ],
                    [
                        InlineKeyboardButton(
                            "🔙 Меню", callback_data="back_to_menu"
                        ),
                    ],
                ]
            )

            await query.message.reply_text(
                signal_text,
                parse_mode=ParseMode.MARKDOWN,
                reply_markup=keyboard,
            )

    elif data == "stats":
        await show_stats(update, context)

    elif data == "info":
        await show_info(update, context)

    elif data == "back_to_menu":
        await show_menu(update, context)


async def show_stats(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показать фейковую статистику."""
    total_signals = random.randint(15000, 45000)
    win_rate = random.uniform(87.0, 96.5)
    today_signals = random.randint(120, 500)
    today_wins = int(today_signals * win_rate / 100)
    users_online = random.randint(1200, 5800)

    stats_text = (
        "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃    📊 *СТАТИСТИКА БОТА*    ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"📈 *Всего сигналов:* `{total_signals:,}`\n"
        f"✅ *Винрейт:* `{win_rate:.1f}%`\n"
        f"📅 *Сигналов сегодня:* `{today_signals}`\n"
        f"🏆 *Выигрышных сегодня:* `{today_wins}`\n"
        f"👥 *Пользователей онлайн:* `{users_online}`\n\n"
        "🔥 *Топ игр по точности:*\n\n"
        f"  1. 🚀 Lucky Jet — `{random.uniform(90, 97):.1f}%`\n"
        f"  2. ✈️ Aviator — `{random.uniform(89, 96):.1f}%`\n"
        f"  3. 💣 Mines — `{random.uniform(88, 95):.1f}%`\n"
        f"  4. 🗼 Towers — `{random.uniform(87, 94):.1f}%`\n"
        f"  5. 🪙 Coin Flip — `{random.uniform(86, 93):.1f}%`\n\n"
        f"⏰ *Обновлено:* `{datetime.now().strftime('%d.%m.%Y %H:%M')}`"
    )

    keyboard = InlineKeyboardMarkup(
        [[InlineKeyboardButton("🔙 Меню", callback_data="back_to_menu")]]
    )

    await update.callback_query.message.reply_text(
        stats_text, parse_mode=ParseMode.MARKDOWN, reply_markup=keyboard
    )


async def show_info(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показать информацию о боте."""
    info_text = (
        "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃     ℹ️ *О БОТЕ*            ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        "🤖 *1WIN Signal Bot* — это бот\n"
        "для получения сигналов на игры\n"
        "платформы 1WIN.\n\n"
        "🎮 *Доступные игры:*\n"
        "  • 🚀 Lucky Jet\n"
        "  • ✈️ Aviator\n"
        "  • 💣 Mines\n"
        "  • 🪙 Coin Flip\n"
        "  • 🗼 Towers\n\n"
        "📋 *Как пользоваться:*\n"
        "  1. Выберите игру\n"
        "  2. Получите сигнал\n"
        "  3. Следуйте указаниям\n"
        "  4. Забирайте выигрыш 💰\n\n"
        "⚡️ *Сигналы обновляются каждые 30 сек*\n\n"
        "⚠️ _Бот предоставлен в ознакомительных_\n"
        "_целях. Играйте ответственно._"
    )

    keyboard = InlineKeyboardMarkup(
        [[InlineKeyboardButton("🔙 Меню", callback_data="back_to_menu")]]
    )

    await update.callback_query.message.reply_text(
        info_text, parse_mode=ParseMode.MARKDOWN, reply_markup=keyboard
    )


async def show_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Вернуться в главное меню через callback."""
    query = update.callback_query
    users_online = random.randint(1200, 5800)

    menu_text = (
        "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃  🎰 *1WIN SIGNAL BOT* 🎰  ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        "📊 *Точность сигналов:* до 97%\n"
        "🔄 *Обновление:* каждые 30 сек\n"
        f"👥 *Онлайн:* {users_online} пользователей\n\n"
        "⬇️ *Выберите игру:*"
    )

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("🚀 Lucky Jet", callback_data="signal_lucky_jet"),
                InlineKeyboardButton("✈️ Aviator", callback_data="signal_aviator"),
            ],
            [
                InlineKeyboardButton("💣 Mines", callback_data="signal_mines"),
                InlineKeyboardButton("🪙 Coin Flip", callback_data="signal_coinflip"),
            ],
            [
                InlineKeyboardButton("🗼 Towers", callback_data="signal_towers"),
            ],
            [
                InlineKeyboardButton("📊 Статистика", callback_data="stats"),
                InlineKeyboardButton("ℹ️ Информация", callback_data="info"),
            ],
        ]
    )

    await query.message.reply_text(
        menu_text, parse_mode=ParseMode.MARKDOWN, reply_markup=keyboard
    )


async def unknown_message(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Обработка неизвестных сообщений."""
    await update.message.reply_text(
        "🤖 Используйте /start для начала работы с ботом.",
        parse_mode=ParseMode.MARKDOWN,
    )


# ──────────────── Запуск бота ────────────────


def main() -> None:
    """Точка входа."""
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("❌ Установите BOT_TOKEN в переменных окружения!")
        print("   export BOT_TOKEN='ваш_токен_от_BotFather'")
        return

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, unknown_message))

    print("✅ Бот запущен!")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
