from aiogram import Router
from aiogram.types import Message
from keyboards.main_menu import main_menu

router = Router()

@router.message(lambda msg: msg.text == "/start")
async def start_handler(message: Message):
    await message.answer("👋 Xush kelibsiz!\nFinance botga hush kelibsiz!", reply_markup=main_menu)