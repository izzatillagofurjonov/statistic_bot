from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from states.finance_state import FinanceState
from database.db import set_budget
from keyboards.main_menu import main_menu
router = Router()

@router.message(lambda msg: msg.text == "⚙️ Budget sozlash")
async def budget_start(message: Message, state: FSMContext):
    await message.answer("Oylik limit kiriting:")
    await state.set_state(FinanceState.waiting_budget)


@router.message(FinanceState.waiting_budget)
async def save_budget(message: Message, state: FSMContext):
    set_budget(message.from_user.id, int(message.text))

    await message.answer("✅ Budget saqlandi!", reply_markup=main_menu)
    await state.clear()