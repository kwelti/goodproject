from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram import Router, types, F
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from bd import days_hours


router = Router()

cancel_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="Скасувати")]],
    resize_keyboard=True
)


class RegistrationStates(StatesGroup):
    date = State()
    time = State()
    problem = State()


@router.message(F.text == "/start")
async def cmd_start(message: types.Message, state: FSMContext):
    await state.clear()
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
    await message.answer('Дякую! Тепер введіть час коли Вам було б зручно підійти', reply_markup=cancel_kb)
    await state.set_state(RegistrationStates.time)



@router.message(RegistrationStates.time, F.text == "Скасувати")
@router.message(RegistrationStates.problem, F.text == "Скасувати")
async def cancel(message: types.Message, state: FSMContext):
    await state.clear()
    start_keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='Записатись на огляд'), KeyboardButton(text='Поглянути ціни')],
            [KeyboardButton(text='Про нас'), KeyboardButton(text="Контакти")]
        ],
        resize_keyboard=True
    )
    await message.answer("Реєстрацію скасовано.", reply_markup=start_keyboard)

@router.message(RegistrationStates.time)
async def process_time(message: types.Message, state:FSMContext):
    try:
        date, time = message.text.split()
    except ValueError:
        await message.answer(
            "Введіть дату і час у форматі:\n14.06 18:00", reply_markup=cancel_kb
        )
        return

    if not (date.count(".") == 1):
        await message.answer("Невірний формат дати. Використовуйте ДД.ММ (наприклад: 14.06 18:00)", reply_markup=cancel_kb)
        return

    month = date.split(".")[1]

    if not (month.isdigit() and 1 <= int(month) <= 12):
        await message.answer("Невірний формат дати. Використовуйте ДД.ММ (наприклад: 14.06 18:00)", reply_markup=cancel_kb)
        return

    if (
            month in days_hours
            and date in days_hours[month]
            and time in days_hours[month][date]
    ):
        await message.answer(
            "❌ Ця година зайнята, оберіть іншу годину", reply_markup=cancel_kb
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


    await state.update_data(date=date, time=time)
    await message.answer('Чудово! Опишіть вашу проблему!', reply_markup=cancel_kb)
    await state.set_state(RegistrationStates.problem)
@router.message(RegistrationStates.problem)
async def process_problem(message: types.Message, state:FSMContext):
    await state.update_data(problem=message.text)
    user_data = await state.get_data()
    await message.answer(
            f"Реєстрація завершена! Ваші дані:\n"
            f"Дата: {user_data.get('date')}\n"
            f"Час: {user_data.get('time')}\n"
            f"Проблема: {user_data.get('problem')}\n"
            f"Чекаємо Вас з нетерпінням!"
    )
    await state.clear()















