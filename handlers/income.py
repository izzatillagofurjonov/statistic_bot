from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from states.finance_state import FinanceState
from keyboards.category_btn import income_btn
from keyboards.main_menu import main_menu
from database.db import add_transaction

router = Router()


# 🔙 ORTGA HANDLER
@router.message(lambda msg: msg.text == "🔙 Ortga")
async def back_handler(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("🏠 Asosiy menu", reply_markup=main_menu)


# 💰 DAROMAD BOSHLASH
@router.message(lambda msg: msg.text == "💰 Daromad qo‘shish")
async def income_start(message: Message, state: FSMContext):
    await message.answer("💰 Summani kiriting:")
    await state.set_state(FinanceState.waiting_income_amount)


# 💵 SUMMA QABUL QILISH
@router.message(FinanceState.waiting_income_amount)
async def income_amount(message: Message, state: FSMContext):
    try:
        amount = int(message.text)
        if amount <= 0:
            raise ValueError
    except:
        await message.answer("❌ Iltimos musbat son kiriting!")
        return

    await state.update_data(amount=amount)
    await message.answer("📂 Kategoriya tanlang:", reply_markup=income_btn)
    await state.set_state(FinanceState.waiting_income_category)


# 📂 KATEGORIYA TANLASH
@router.message(FinanceState.waiting_income_category)
async def income_category(message: Message, state: FSMContext):
    data = await state.get_data()

    add_transaction(
        message.from_user.id,
        data['amount'],
        "income",
        message.text
    )

    # 🔥 BONUS ANALIZ
    analysis = analyze(data['amount'])

    await message.answer(
        f"✅ Daromad qo‘shildi!\n\n{analysis}",
        reply_markup=main_menu
    )

    await state.clear()


# 🔥 ANALIZ
def analyze(amount):
    if amount > 5000000:
        return "🔥 Juda yaxshi daromad!"
    elif amount > 1000000:
        return "💪 Yaxshi daromad"
    else:
        return "🙂 Yaxshi, davom eting!"