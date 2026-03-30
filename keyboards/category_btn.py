from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from numpy.ma.extras import row_stack

income_btn = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💼 Ish haqi")],
        [KeyboardButton(text="🎁 Bonus")],
        [KeyboardButton(text="💵 Qo‘shimcha")]
    ],
    resize_keyboard=True
)

expense_btn = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🍔 Ovqat")],
        [KeyboardButton(text="🚕 Transport")],
        [KeyboardButton(text="🏠 Uy")],
        [KeyboardButton(text="🎮 O‘yin")],
        [KeyboardButton(text="📦 Boshqa")]
    ],
    resize_keyboard=True
)

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

delete_confirm = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Ha", callback_data="confirm_delete"),
            InlineKeyboardButton(text="❌ Yo‘q", callback_data="cancel_delete")
        ]
    ]
)


from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

report_btn = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📅 Kunlik")],
        [KeyboardButton(text="📅 Haftalik")],
        [KeyboardButton(text="📅 Oylik")],
        [KeyboardButton(text="🔙 Ortga")]
    ],
    resize_keyboard=True
)