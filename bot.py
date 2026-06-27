import asyncio

from aiogram import Bot, Dispatcher
from main_router import router

TOKEN = "8373696022:AAH0SS1M-fM_fmI_GqC1THf2EQmer3nvIjw"

bot = Bot(token=TOKEN)
dp = Dispatcher()

async def main():
    dp.include_router(router)
    try:
        await dp.start_polling(bot)
    except Exception as e:
        print(f"Помилка бота: {e}")

if __name__ == "__main__":
    print("Бот запускається...")
    asyncio.run(main())
    print("Бот зупинено.")
