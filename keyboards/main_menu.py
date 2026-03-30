from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💰 Daromad qo‘shish")],
        [KeyboardButton(text="💸 Xarajat qo‘shish")],
        [KeyboardButton(text="📊 Statistika")],
        [KeyboardButton(text="⚙️ Budget sozlash")],
        [KeyboardButton(text="🗑 Xarajatlarni o‘chirish")]
    ],
    resize_keyboard=True
)