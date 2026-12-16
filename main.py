import asyncio
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

try:
    from KosmosBot.handler import setup_message_routers
except ModuleNotFoundError:
    from handler import setup_message_routers


load_dotenv()
API_TOKEN = os.getenv("BOT_TOKEN")

if not API_TOKEN:
    raise ValueError(".env ichiga BOT_TOKEN yozing")

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


async def main():
    dp.include_router(setup_message_routers())
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
