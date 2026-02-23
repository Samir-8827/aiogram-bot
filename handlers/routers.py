from aiogram import Router, F
from aiogram.filters import Command 
from aiogram.types import (
    Message,
    FSInputFile,
    ReplyKeyboardMarkup, 
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery
)
import aiosqlite
from aiogram import Bot
import asyncio

router = Router()

subscribers = set()

async def notifier(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, "ВСС")
                except Exception:
                    pass
        await asyncio.sleep(10)

@router.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Hello!\n\n"
        "Команды:\n"
        "/subscribe\n"
        "/unsubsribe\n"
        "/subscribers"
        )

@router.message(Command("subscribe"))
async def subscribe(message: Message):
    user_id = message.from_user.id

    subscribers.add(user_id)

    await message.answer("Вы подписались!")


@router.message(Command("unsubsribe"))
async def unsubsribe(message: Message):
    user_id = message.from_user.id

    subscribers.discard(user_id)

    await message.answer("Вы отписались!")


@router.message(Command("subscribers"))
async def subscribers_a(message: Message):
    if not subscribers:
        await message.answer("Пока никого нет")
        return
    
    text = "Подписчики:\n"
    for uid in subscribers:
        text += f"{uid}\n"

    await message.answer(text)