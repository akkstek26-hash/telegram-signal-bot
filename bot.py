#!/usr/bin/env python3
"""
══════════════════════════════════════════
   🎰 1WIN SIGNAL BOT — Telegram
   Визуальный демо-бот (не рабочий)
══════════════════════════════════════════

Запуск:
    1. Вставьте свой токен от @BotFather в переменную BOT_TOKEN ниже
       (или задайте через переменную окружения BOT_TOKEN)
    2. python bot.py

Зависимости устанавливаются автоматически при первом запуске.
"""

# ──────────── Автоустановка зависимостей ────────────
import subprocess
import sys

def _install_deps():
    """Автоматически ставит python-telegram-bot если его нет."""
    try:
        import telegram  # noqa: F401
    except ImportError:
        print("📦 Устанавливаю python-telegram-bot...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "python-telegram-bot==21.6"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print("✅ Установлено!")

_install_deps()

# ──────────── Импорты ────────────
import asyncio
import os
import random
import logging
from datetime import datetime

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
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

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ╔══════════════════════════════════════════════════════════╗
# ║  ⚠️  ВСТАВЬТЕ СВОЙ ТОКЕН СЮДА (от @BotFather)         ║
# ╚══════════════════════════════════════════════════════════╝
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8755956950:AAHvYKdkq2U4Q5pT1eUfqt7ymxPQ52UnEwc")


# ══════════════════════════════════════════
#              ИГРОВЫЕ ДАННЫЕ
# ══════════════════════════════════════════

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


# ══════════════════════════════════════════
#           ГЕНЕРАТОРЫ СИГНАЛОВ
# ══════════════════════════════════════════

def _bar(percent: int) -> str:
    """Прогресс-бар: ▓▓▓▓▓▓▓░░░"""
    filled = round(percent / 10)
    return "▓" * filled + "░" * (10 - filled)


def signal_lucky_jet() -> str:
    coeff = random.choice(GAMES["lucky_jet"]["coefficients"])
    acc = random.choice(SIGNAL_ACCURACY)
    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃   🚀 *LUCKY JET*   ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"🎯 *Коэффициент:* `x{coeff}`\n"
        f"📊 *Точность:* {acc}%\n"
        f"┃ {_bar(acc)} ┃\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Сделайте ставку и заберите на указанном коэффициенте_"
    )


def signal_aviator() -> str:
    coeff = random.choice(GAMES["aviator"]["coefficients"])
    acc = random.choice(SIGNAL_ACCURACY)
    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃    ✈️ *AVIATOR*     ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"🎯 *Забрать на:* `x{coeff}`\n"
        f"📊 *Точность:* {acc}%\n"
        f"┃ {_bar(acc)} ┃\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Ставьте и забирайте при достижении коэффициента_"
    )


def signal_mines() -> str:
    stars = random.choice(GAMES["mines"]["stars"])
    mines = random.choice(GAMES["mines"]["mines_count"])
    acc = random.choice(SIGNAL_ACCURACY)

    grid = [["⬛"] * 5 for _ in range(5)]
    for r, c in random.sample(
        [(r, c) for r in range(5) for c in range(5)],
        k=random.randint(3, 8),
    ):
        grid[r][c] = "⭐"

    grid_str = "\n".join("  ".join(row) for row in grid)

    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃     💣 *MINES*      ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"💣 *Кол-во мин:* `{mines}`\n"
        f"⭐ *Звёзд:* `{stars}`\n"
        f"📊 *Точность:* {acc}%\n"
        f"┃ {_bar(acc)} ┃\n\n"
        f"🗺 *Карта:*\n\n{grid_str}\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Нажимайте только на отмеченные клетки_ ⭐"
    )


def signal_coinflip() -> str:
    side = random.choice(GAMES["coinflip"]["sides"])
    acc = random.choice(SIGNAL_ACCURACY)
    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃   🪙 *COIN FLIP*    ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"🎯 *Ставить на:* `{side}`\n"
        f"📊 *Точность:* {acc}%\n"
        f"┃ {_bar(acc)} ┃\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Следуйте сигналу для выигрыша_"
    )


def signal_towers() -> str:
    difficulty = random.choice(GAMES["towers"]["difficulty"])
    acc = random.choice(SIGNAL_ACCURACY)

    rows = random.randint(4, 7)
    tower = []
    for _ in range(rows):
        row = ["❌"] * 3
        row[random.randint(0, 2)] = "✅"
        tower.append(row)

    tower_str = "\n".join(
        f"  Этаж {i + 1}:  " + "  ".join(row)
        for i, row in enumerate(reversed(tower))
    )

    return (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃    🗼 *TOWERS*      ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"⚙️ *Сложность:* `{difficulty}`\n"
        f"📊 *Точность:* {acc}%\n"
        f"┃ {_bar(acc)} ┃\n\n"
        f"🗺 *Путь:*\n\n{tower_str}\n\n"
        f"⏰ *Время:* `{datetime.now().strftime('%H:%M:%S')}`\n"
        "🔐 *Статус:* Сигнал подтверждён ✅\n\n"
        "💡 _Нажимайте только на_ ✅"
    )


GENERATORS = {
    "lucky_jet": signal_lucky_jet,
    "aviator": signal_aviator,
    "mines": signal_mines,
    "coinflip": signal_coinflip,
    "towers": signal_towers,
}


# ══════════════════════════════════════════
#            КЛАВИАТУРЫ
# ══════════════════════════════════════════

def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🚀 Lucky Jet", callback_data="sig_lucky_jet"),
            InlineKeyboardButton("✈️ Aviator", callback_data="sig_aviator"),
        ],
        [
            InlineKeyboardButton("💣 Mines", callback_data="sig_mines"),
            InlineKeyboardButton("🪙 Coin Flip", callback_data="sig_coinflip"),
        ],
        [InlineKeyboardButton("🗼 Towers", callback_data="sig_towers")],
        [
            InlineKeyboardButton("📊 Статистика", callback_data="stats"),
            InlineKeyboardButton("ℹ️ Инфо", callback_data="info"),
        ],
    ])


def back_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("🔙 Меню", callback_data="menu")]]
    )


def signal_keyboard(game_key: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔄 Новый сигнал", callback_data=f"sig_{game_key}")],
        [InlineKeyboardButton("🔙 Меню", callback_data="menu")],
    ])


# ══════════════════════════════════════════
#          АНИМАЦИЯ ЗАГРУЗКИ
# ══════════════════════════════════════════

async def loading_animation(update: Update, game_name: str) -> None:
    """Анимация «анализа» перед выдачей сигнала."""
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


# ══════════════════════════════════════════
#              ХЕНДЛЕРЫ
# ══════════════════════════════════════════

async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /start — приветствие + главное меню."""
    user = update.effective_user
    text = (
        "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃  🎰 *1WIN SIGNAL BOT* 🎰  ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        f"👋 Привет, *{user.first_name}*!\n\n"
        "🤖 Я — бот для получения сигналов\n"
        "на игры *1WIN*.\n\n"
        "📊 *Точность сигналов:* до 97%\n"
        "🔄 *Обновление:* каждые 30 сек\n"
        f"👥 *Онлайн:* {random.randint(1200, 5800)} пользователей\n\n"
        "⬇️ *Выберите игру для получения сигнала:*"
    )
    await update.message.reply_text(
        text, parse_mode=ParseMode.MARKDOWN, reply_markup=main_keyboard()
    )


async def cb_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка нажатий на inline-кнопки."""
    query = update.callback_query
    await query.answer()
    data = query.data

    # ── Сигналы ──
    if data.startswith("sig_"):
        game_key = data[4:]
        if game_key in GENERATORS:
            await loading_animation(update, GAMES[game_key]["name"])
            text = GENERATORS[game_key]()
            await query.message.reply_text(
                text,
                parse_mode=ParseMode.MARKDOWN,
                reply_markup=signal_keyboard(game_key),
            )

    # ── Статистика ──
    elif data == "stats":
        total = random.randint(15000, 45000)
        wr = random.uniform(87.0, 96.5)
        today = random.randint(120, 500)
        today_w = int(today * wr / 100)
        text = (
            "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
            "┃    📊 *СТАТИСТИКА БОТА*    ┃\n"
            "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
            f"📈 *Всего сигналов:* `{total:,}`\n"
            f"✅ *Винрейт:* `{wr:.1f}%`\n"
            f"📅 *Сигналов сегодня:* `{today}`\n"
            f"🏆 *Выигрышных сегодня:* `{today_w}`\n"
            f"👥 *Онлайн:* `{random.randint(1200, 5800)}`\n\n"
            "🔥 *Топ игр по точности:*\n\n"
            f"  1. 🚀 Lucky Jet — `{random.uniform(90, 97):.1f}%`\n"
            f"  2. ✈️ Aviator — `{random.uniform(89, 96):.1f}%`\n"
            f"  3. 💣 Mines — `{random.uniform(88, 95):.1f}%`\n"
            f"  4. 🗼 Towers — `{random.uniform(87, 94):.1f}%`\n"
            f"  5. 🪙 Coin Flip — `{random.uniform(86, 93):.1f}%`\n\n"
            f"⏰ *Обновлено:* `{datetime.now().strftime('%d.%m.%Y %H:%M')}`"
        )
        await query.message.reply_text(
            text, parse_mode=ParseMode.MARKDOWN, reply_markup=back_keyboard()
        )

    # ── Информация ──
    elif data == "info":
        text = (
            "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
            "┃        ℹ️ *О БОТЕ*          ┃\n"
            "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
            "🤖 *1WIN Signal Bot* — бот для\n"
            "получения сигналов на игры 1WIN.\n\n"
            "🎮 *Доступные игры:*\n"
            "  • 🚀 Lucky Jet\n"
            "  • ✈️ Aviator\n"
            "  • 💣 Mines\n"
            "  • 🪙 Coin Flip\n"
            "  • 🗼 Towers\n\n"
            "📋 *Как пользоваться:*\n"
            "  1️⃣ Выберите игру\n"
            "  2️⃣ Получите сигнал\n"
            "  3️⃣ Следуйте указаниям\n"
            "  4️⃣ Забирайте выигрыш 💰\n\n"
            "⚡️ *Сигналы обновляются каждые 30 сек*\n\n"
            "⚠️ _Бот создан в демонстрационных целях._\n"
            "_Играйте ответственно._"
        )
        await query.message.reply_text(
            text, parse_mode=ParseMode.MARKDOWN, reply_markup=back_keyboard()
        )

    # ── Возврат в меню ──
    elif data == "menu":
        text = (
            "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓\n"
            "┃  🎰 *1WIN SIGNAL BOT* 🎰  ┃\n"
            "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
            "📊 *Точность:* до 97%\n"
            "🔄 *Обновление:* каждые 30 сек\n"
            f"👥 *Онлайн:* {random.randint(1200, 5800)}\n\n"
            "⬇️ *Выберите игру:*"
        )
        await query.message.reply_text(
            text, parse_mode=ParseMode.MARKDOWN, reply_markup=main_keyboard()
        )


async def any_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Ответ на любое текстовое сообщение."""
    await update.message.reply_text(
        "🤖 Нажмите /start чтобы открыть меню."
    )


# ══════════════════════════════════════════
#               ЗАПУСК
# ══════════════════════════════════════════

def main() -> None:
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        print()
        print("╔══════════════════════════════════════════════════╗")
        print("║  ❌  Токен бота не установлен!                  ║")
        print("║                                                  ║")
        print("║  Способ 1 — переменная окружения:               ║")
        print("║    export BOT_TOKEN='ваш_токен'                 ║")
        print("║    python bot.py                                 ║")
        print("║                                                  ║")
        print("║  Способ 2 — вставьте токен в код:               ║")
        print("║    Откройте bot.py, найдите строку BOT_TOKEN    ║")
        print("║    и замените YOUR_BOT_TOKEN_HERE на ваш токен  ║")
        print("║                                                  ║")
        print("║  Получить токен: @BotFather в Telegram           ║")
        print("╚══════════════════════════════════════════════════╝")
        print()
        return

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CallbackQueryHandler(cb_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, any_text))

    print()
    print("╔══════════════════════════════════════════════════╗")
    print("║  ✅  1WIN Signal Bot запущен!                   ║")
    print("║  🤖  Откройте бота в Telegram и нажмите /start  ║")
    print("╚══════════════════════════════════════════════════╝")
    print()

    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
