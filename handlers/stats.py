from aiogram import Router
from aiogram.types import Message, CallbackQuery
from keyboards.main_menu import main_menu
from database.db import get_stats, get_budget, get_period_stats, clear_all_data

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

router = Router()

from keyboards.category_btn import report_btn

@router.message(lambda msg: msg.text == "📅 Hisobot")
async def report_menu(message: Message):
    await message.answer(
        "📅 Qaysi davrni tanlaysiz?",
        reply_markup=report_btn
    )


# 🔙 ORTGA
@router.message(lambda msg: msg.text == "🔙 Ortga")
async def back_handler(message: Message):
    await message.answer("🏠 Asosiy menu", reply_markup=main_menu)


# 📊 STATISTIKA
@router.message(lambda msg: msg.text == "📊 Statistika")
async def stats_handler(message: Message):
    income, expense = get_stats(message.from_user.id)
    balance = income - expense

    text = f"""
📊 Statistika:

💰 Daromad: {income}
💸 Xarajat: {expense}
📈 Qoldiq: {balance}
"""

    # 🔥 ANALIZ
    if expense > income:
        text += "\n⚠️ Siz zarar qilyapsiz!"
    else:
        text += "\n✅ Moliyaviy holat yaxshi"

    # ⚠️ BUDGET
    budget = get_budget(message.from_user.id)
    if budget and expense > budget:
        text += "\n🚨 Budgetdan oshdingiz!"

    await message.answer(text, reply_markup=main_menu)


# 📅 HISOBOT MENU
@router.message(lambda msg: msg.text == "📅 Hisobot")
async def report_menu(message: Message):
    await message.answer(
        "📅 Davrni tanlang:\n\n1️⃣ Kun\n7️⃣ Hafta\n30️⃣ Oy\n\n🔙 Ortga bosishingiz mumkin",
        reply_markup=main_menu
    )


# 📊 HISOBOT
@router.message(lambda msg: msg.text in ["1", "7", "30"])
async def report_handler(message: Message):
    days = int(message.text)

    income, expense = get_period_stats(message.from_user.id, days)

    await message.answer(f"""
📊 {days} kunlik hisobot:

💰 Daromad: {income}
💸 Xarajat: {expense}
📈 Qoldiq: {income - expense}
""", reply_markup=main_menu)


# 🗑 DELETE BUTTON
delete_expense_btn = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Ha", callback_data="confirm_delete_expense"),
            InlineKeyboardButton(text="❌ Yo‘q", callback_data="cancel_delete_expense")
        ]
    ]
)


@router.message(lambda msg: msg.text == "🗑 Xarajatlarni o‘chirish")
async def delete_expense(message: Message):
    await message.answer(
        "⚠️ Barcha xarajatlarni o‘chirmoqchimisiz?",
        reply_markup=delete_expense_btn
    )

# ✅ CONFIRM
@router.callback_query(lambda c: c.data == "confirm_delete")
async def confirm_delete(call: CallbackQuery):
    clear_transactions(call.from_user.id)

    await call.message.edit_text("✅ Statistika o‘chirildi!")
    await call.message.answer("🏠 Asosiy menu", reply_markup=main_menu)


# ❌ CANCEL
@router.callback_query(lambda c: c.data == "cancel_delete")
async def cancel_delete(call: CallbackQuery):
    await call.message.edit_text("❌ Bekor qilindi")


@router.message(lambda msg: msg.text == "📅 Kunlik")
async def daily_report(message: Message):
    income, expense = get_period_stats(message.from_user.id, 1)

    await message.answer(f"""
📊 Kunlik hisobot:

💰 Daromad: {income}
💸 Xarajat: {expense}
📈 Qoldiq: {income - expense}
""", reply_markup=main_menu)


@router.message(lambda msg: msg.text == "📅 Haftalik")
async def weekly_report(message: Message):
    income, expense = get_period_stats(message.from_user.id, 7)

    await message.answer(f"""
📊 Haftalik hisobot:

💰 Daromad: {income}
💸 Xarajat: {expense}
📈 Qoldiq: {income - expense}
""", reply_markup=main_menu)


@router.message(lambda msg: msg.text == "📅 Oylik")
async def monthly_report(message: Message):
    income, expense = get_period_stats(message.from_user.id, 30)

    await message.answer(f"""
📊 Oylik hisobot:

💰 Daromad: {income}
💸 Xarajat: {expense}
📈 Qoldiq: {income - expense}
""", reply_markup=main_menu)