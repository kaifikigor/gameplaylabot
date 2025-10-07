import asyncio
import json
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from datetime import datetime
from aiogram import Bot , Dispatcher , F , types
from aiogram.filters.command import Command
from random import randint
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
import router10
import router11
bot = Bot(token = '8286904827:AAHUMD2dP8t8TIY_Oj7pSYNW6g6TQKucStU' , default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher(storage=MemoryStorage())
dp.include_router(router10.router)
dp.include_router(router11.router)
print("бот запущен")
asyncio.run(dp.start_polling(bot))