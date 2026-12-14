from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from aiogram import html

router = Router()

@router.message(CommandStart())
async def command_start_handler(message: Message):
    await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!")
    
@router.message(Command("help"))
async def command_help_handler(message: Message):
    await message.answer("I can help you with that!")