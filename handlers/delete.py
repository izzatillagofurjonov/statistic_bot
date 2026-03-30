from aiogram import Router
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

from database.db import clear_all_data
from keyboards.main_menu import main_menu

router = Router()

# 🔘 INLINE BUTTON
delete_all_btn = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Ha", callback_data="confirm_delete_all"),
            InlineKeyboardButton(text="❌ Yo‘q", callback_data="cancel_delete_all")
        ]
    ]
)

# 🗑 BUTTON BOSILGANDA
@router.message(lambda msg: msg.text == "🗑 Barchasini o‘chirish")
async def delete_all(message: Message):
    await message.answer(
        "⚠️ Barcha ma’lumotlarni (daromad + xarajat + budget) o‘chirmoqchimisiz?",
        reply_markup=delete_all_btn
    )


@router.callback_query(lambda c: c.data == "confirm_delete_all")
async def confirm_delete_all(call: CallbackQuery):
    clear_all_data(call.from_user.id)

    await call.message.edit_text("✅ Barcha ma’lumotlar o‘chirildi!")
    await call.message.answer("🏠 Asosiy menu", reply_markup=main_menu)


# ❌ YO‘Q BOSILSA
@router.callback_query(lambda c: c.data == "cancel_delete_all")
async def cancel_delete_all(call: CallbackQuery):
    await call.message.edit_text("❌ Bekor qilindi")
    await call.message.answer("🏠 Asosiy menu", reply_markup=main_menu)