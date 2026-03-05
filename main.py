# надо сделать новый файл users.json
import asyncio
import random
import json, os

DB_FILE = "users.json"

def load_users():
    global users

def save_users():
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4)

from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardButton


bot = Bot(token="your token")
dp = Dispatcher()


users = {}
load_users()


@dp.message(Command('start'))
async def start(message: types.Message):
    if message.from_user.id not in users:
        users[message.from_user.id] = {
            "money": 100

        }
        save_users()

    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text="Рулетка",
            callback_data="roulette"
        )
    )

    await message.reply(
        text="Привіт це старт",
        reply_markup=keyboard.as_markup()
    )


@dp.callback_query(F.data == "main")
async def start(callback: types.CallbackQuery):
    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text="Рулетка",
            callback_data="roulette"
        )
    )

    await callback.message.edit_text(
        text="Привіт це старт",
        reply_markup=keyboard.as_markup()
    )


@dp.callback_query(F.data == "roulette")
async def start(callback: types.CallbackQuery):
    keyboard = InlineKeyboardBuilder()

    if users[callback.from_user.id]["money"] > 0:
        keyboard.row(
            InlineKeyboardButton(
                text="Поставити все",
                callback_data="1roulette:100"
            )
        )

        keyboard.row(
            InlineKeyboardButton(
                text="Поставити 10%",
                callback_data="1roulette:10"
            ),
            InlineKeyboardButton(
                text="Поставити 30%",
                callback_data="1roulette:30"
            ),
            InlineKeyboardButton(
                text="Поставити 50%",
                callback_data="1roulette:50"
            )
        )
    keyboard.row(
        InlineKeyboardButton(
            text="Назад",
            callback_data="main"
        )
    )

    await callback.message.edit_text(
        text="<b>Рулетка</b>"
        f"\nБаланс: {round(users[callback.from_user.id]["money"], 2)}",
        reply_markup=keyboard.as_markup(),
        parse_mode="html"
    )


@dp.callback_query(F.data.startswith("1roulette"))
async def start(callback: types.CallbackQuery):
    action, bet = callback.data.split(":")

    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text="Зелене",
            callback_data=f"2roulette:{bet}:green"
        )
    )
    keyboard.row(
        InlineKeyboardButton(
            text="Червоне",
            callback_data=f"2roulette:{bet}:red"
        ),
        InlineKeyboardButton(
            text="Чорне",
            callback_data=f"2roulette:{bet}:black"
        )
    )
    keyboard.row(
        InlineKeyboardButton(
            text="Назад",
            callback_data="roulette"
        )
    )

    await callback.message.edit_text(
        text="<b>Рулетка</b>"
             f"\nСтавка: {bet}%"
             f"\nБаланс: {round(users[callback.from_user.id]["money"], 2)}",
        reply_markup=keyboard.as_markup(),
        parse_mode="html"
    )


@dp.callback_query(F.data.startswith("2roulette"))
async def start(callback: types.CallbackQuery):
    action, bet, target = callback.data.split(":")

    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text="Продовжити",
            callback_data="roulette"
        )
    )

    colors = {
        "red": "червоне",
        "black": "чорне",
        "green": "зелене"
    }

    reds = [32, 19, 21, 25, 34, 27, 36, 30, 23, 5, 16, 1, 14, 9, 18, 7, 12, 3]
    blacks = [15, 4, 2, 17, 6, 13, 11, 8, 10, 24, 33, 20, 31, 22, 29, 28, 35, 26]

    rand_num = random.randint(0, 36)
    if rand_num in reds:
        rand_color = "red"

    elif rand_num in blacks:
        rand_color = "black"

    else:
        rand_color = "green"

    if target == rand_color:
        if rand_color == "green":
            k = 40
        else:
            k = 1

        result = round((int(bet) / 100) * users[callback.from_user.id]["money"] * k, 2)

    else:
        result = -round((int(bet) / 100) * users[callback.from_user.id]["money"], 2)

    users[callback.from_user.id]["money"] += result
    save_users()

    await callback.message.edit_text(
        text="<b>Рулетка</b>"
             f"\nНа {colors.get(target)}"
             f"\nСтавка: {bet}%"
             f"\nБаланс: {round(users[callback.from_user.id]["money"], 2)}"
             f"\n\nВипало {rand_num} {colors.get(rand_color)}"
             f"\nРезультат: {result}"
             f"\nБаланс: {round(users[callback.from_user.id]["money"], 2)}",
        reply_markup=keyboard.as_markup(),
        parse_mode="html"
    )


async def main():
    await dp.start_polling(bot)


asyncio.run(main())
