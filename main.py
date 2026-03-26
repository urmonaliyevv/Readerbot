import asyncio
from aiogram import Bot, Dispatcher
from routers import user, admin
from config import BOT_TOKEN

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Routerlarni ulash tartibi MUHIM ❗
    dp.include_router(admin.router)
    dp.include_router(user.router)

    print("✅ Bot ishga tushdi...")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())