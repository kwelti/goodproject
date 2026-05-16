import asyncio

from aiogram import Bot, Dispatcher,Router ,types, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext # Імпорт FSMContext
from aiogram.fsm.state import State, StatesGroup # Імпорт State та StatesGroup
from aiogram.exceptions import TelegramAPIError
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

TOKEN = "8373696022:AAH0SS1M-fM_fmI_GqC1THf2EQmer3nvIjw"

bot = Bot(token="8373696022:AAH0SS1M-fM_fmI_GqC1THf2EQmer3nvIjw")
dp = Dispatcher()
router = Router()

@router.message(F.text == "/start")
async def cmd_start(message: types.Message):
    start_keyboard =ReplyKeyboardMarkup(
        keyboard =[
            [KeyboardButton(text='Записатись на огляд'),KeyboardButton(text='Поглянути ціни')],
            [KeyboardButton(text = 'Про нас'), KeyboardButton(text="Контакти")]
        ],
        resize_keyboard= True,
        one_time_keyboard = False
    )
    await message.answer("Привіт! Оберіть потрібний пункт!", reply_markup = start_keyboard)
@router.message(F.text =="Записатись на огляд")
async def show_menu(message: types.Message):
    menu_options_keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text= "Оберіть дату"), KeyboardButton(text="Оберіть час")],
            [KeyboardButton(text="Напишіть проблему або послугу."), KeyboardButton(text="Назад до головного")]
        ],
        resize_keyboard = True
    )
    await message.answer('Оберіть відповідні параметри:', reply_markup=menu_options_keyboard)
async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    print("Бот запускається...")
    asyncio.run(main())
    print("Бот зупинено.")