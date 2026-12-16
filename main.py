import asyncio
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from handler import setup_message_routers


load_dotenv()
API_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


async def main():
    dp.include_router(setup_message_routers())
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
