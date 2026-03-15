import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "autohitter"))
os.chdir(os.path.join(os.path.dirname(__file__), "autohitter"))

import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from commands import router

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
dp.include_router(router)

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    try:
        await dp.start_polling(bot, skip_updates=True)
    finally:
        from functions.charge_functions import _session
        if _session and not _session.closed:
            await _session.close()

if __name__ == "__main__":
    asyncio.run(main())
