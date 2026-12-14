import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from bot.config import get_token
from bot.handlers.start import router as start_router

async def main() -> None:
  bot = Bot(
    token=get_token(),
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
  )
  dp = Dispatcher()
  dp.include_routers(start_router)
  
  print("Starting bot...")
  await dp.start_polling(bot)
  
if __name__ == "__main__":
  logging.basicConfig(level=logging.INFO, stream=sys.stdout)
  asyncio.run(main())
