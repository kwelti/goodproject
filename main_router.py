import asyncio
from aiogram.fsm.context import FSMContext # Імпорт FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram import Bot, Dispatcher,Router ,types, F
from aiogram.filters import CommandStart
from bd import days_hours

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove


router = Router()


class RegistrationStates(StatesGroup):
    date = State()
    time = State()
    problem = State()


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
async def reg(message: types.Message, state:FSMContext):
    # message.name
    await message.answer('Дякую! Тепер введіть час коли Вам було б зручно підійти')
    await state.set_state(RegistrationStates.time)



@router.message(RegistrationStates.time)
async def process_time(message: types.Message, state:FSMContext):

    await state.set_state(RegistrationStates.time)

    try:
        date, time = message.text.split()
    except ValueError:
        await message.answer(
            "Введіть дату і час у форматі:\n14.06 18:00"
        )
        return

    month = date.split(".")[1]

    if (
            month in days_hours
            and date in days_hours[month]
            and time in days_hours[month][date]
    ):
        await message.answer(
            "❌ Ця година зайнята, оберіть іншу годину"
        )
        return

    if month not in days_hours:
        days_hours[month] = {}

    if date not in days_hours[month]:
        days_hours[month][date] = []

    days_hours[month][date].append(time)

    await message.answer(
        f"✅ Вас записано на {date} о {time}"
    )


    await state.update_data(time=message.text)
    await message.answer('Чудово! Опишіть вашу проблему!')
    await state.set_state(RegistrationStates.problem)
@router.message(RegistrationStates.problem)
async def process_problem(message: types.Message, state:FSMContext):
    await state.update_data(problem=message.text)
    user_data = await state.get_data()
    await message.answer(
            f"Реєстрація завершена! Ваші дані:\n"
            f"Дата: {user_data.get('date')}\n"
            f"Час: {user_data.get('time')}\n"
            f"Проблема: {user_data.get('problem')}"
            f"Чекаємо Вас з нетерпінням!"
    )
    await state.clear()















