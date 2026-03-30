import asyncio
from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from database.db import create_tables

# 🔥 handlerlarni import qilamiz
from handlers import start, income, expense, stats, budget, delete

# 🔥 bot va dispatcher yaratamiz
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# 🔗 routerlarni ulaymiz
dp.include_router(start.router)
dp.include_router(income.router)
dp.include_router(expense.router)
dp.include_router(stats.router)
dp.include_router(budget.router)
dp.include_router(delete.router)


async def main():
    create_tables()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())