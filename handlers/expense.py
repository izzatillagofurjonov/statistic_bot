from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from states.finance_state import FinanceState
from keyboards.category_btn import expense_btn
from keyboards.main_menu import main_menu
from database.db import add_transaction

router = Router()


# 🔙 ORTGA HANDLER (HAMMA JOYDA ISHLAYDI)
@router.message(lambda msg: msg.text == "🔙 Ortga")
async def back_handler(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("🏠 Asosiy menu", reply_markup=main_menu)


# 💸 XARAJAT BOSHLASH
@router.message(lambda msg: msg.text == "💸 Xarajat qo‘shish")
async def expense_start(message: Message, state: FSMContext):
    await message.answer("💸 Summani kiriting:")
    await state.set_state(FinanceState.waiting_expense_amount)


# 💰 SUMMA QABUL QILISH
@router.message(FinanceState.waiting_expense_amount)
async def expense_amount(message: Message, state: FSMContext):
    try:
        amount = int(message.text)
    except:
        await message.answer("❌ Iltimos faqat son kiriting!")
        return

    await state.update_data(amount=amount)
    await message.answer("📂 Kategoriya tanlang:", reply_markup=expense_btn)
    await state.set_state(FinanceState.waiting_expense_category)


# 📂 KATEGORIYA TANLASH
@router.message(FinanceState.waiting_expense_category)
async def expense_category(message: Message, state: FSMContext):
    data = await state.get_data()

    add_transaction(
        message.from_user.id,
        data['amount'],
        "expense",
        message.text
    )

    # 🔥 ANALIZ
    analysis = analyze(data['amount'])

    await message.answer(
        f"✅ Xarajat qo‘shildi!\n\n{analysis}",
        reply_markup=main_menu
    )

    await state.clear()


# 🔥 ANALIZ FUNKSIYA
def analyze(expense):
    if expense > 1000000:
        return "⚠️ Juda ko‘p xarajat qilyapsiz!"
    elif expense > 500000:
        return "🤔 Xarajatlar biroz yuqori"
    else:
        return "✅ Hammasi yaxshi"