import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

from config import TOKEN
import keyboards as kb

from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

class UserForm(StatesGroup):
    number = State()

def get_category_name(category_key: str) -> str:
    category_names = {
        'partial_repair': 'Ремонт одной комнаты/Санузла/Частичный ремонт',
        'apartment_repair': 'Ремонт квартиры по ключ',
        'commercial_repair': 'Ремонт коммерческого помещения',
        'private_house_repair': 'Ремонт/Строительство частного дома',
        'electrics_plumbing': 'Работы по электрике/сантехнике',
        'request_call': 'Связь с менеджером'
    }
    return category_names.get(category_key, category_key)

# Функция для проверки номера телефона
def is_valid_phone(phone: str) -> bool:
    import re
    cleaned_phone = re.sub(r'[^\d+]', '', phone)
    return len(cleaned_phone) >= 10

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Добро пожаловать в Строймастер бот! '
                         'Выберите, что Вас интересует:', reply_markup= kb.settings)


@dp.callback_query(F.data.in_(['partial_repair', 'apartment_repair', 'commercial_repair', 'private_house_repair','electrics_plumbing', 'request_call']))
async def handle_multiple_callbacks(callback: CallbackQuery, state: FSMContext):
    await state.update_data(category=callback.data)
    await state.set_state(UserForm.number)
    await callback.message.answer('Оставьте контактный номер для связи с менеджером ',
                                  reply_markup=kb.keyboard)
    await callback.answer()


@dp.callback_query(F.data== 'contact_operator')
async def contact_operator(callback: CallbackQuery):
    await callback.message.answer('Позвоните нам по номеру 8(812)660-**-** в рабочее время (пн-пт 10:00 - 19:00)',
                                  reply_markup= kb.operator)


@dp.message(UserForm.number, F.contact | F.text)
async def process_phone(message: Message, state: FSMContext):
    # Получаем номер телефона
    if message.contact:
        phone = message.contact.phone_number
    else:
        phone = message.text

    # Проверяем, что это действительно номер телефона
    if not is_valid_phone(phone):
        await message.answer("Пожалуйста, введите корректный номер телефона")
        return

    # Получаем сохраненную категорию
    data = await state.get_data()
    category = data.get('category', 'Неизвестная категория')
    MANAGER_CHAT_ID = "CHAT_ID"

    user_info = f"Пользователь: @{message.from_user.username}" if message.from_user.username else f"Имя: {message.from_user.full_name}"

    manager_message = (
        f"Категория: {get_category_name(category)}\n"
        f"Телефон: {phone}\n"
    )

    try:
        # Отправляем сообщение менеджеру
        await bot.send_message(
            chat_id=MANAGER_CHAT_ID,
            text=manager_message
        )

        # Подтверждаем пользователю
        await message.answer(
            "✅ Спасибо! Ваш номер получен. Менеджер свяжется с Вами в течение 15 минут.",
            reply_markup=ReplyKeyboardRemove()
        )

    except Exception as e:
        await message.answer(
            "❌ Произошла ошибка при отправке данных. Пожалуйста, попробуйте позже.",
            reply_markup=ReplyKeyboardRemove()
        )
        print(f"Ошибка отправки: {e}")

    # Завершаем состояние
    await state.clear()


async def main():
    logging.basicConfig(level=logging.INFO)
    try:
        await dp.start_polling(bot)
    except KeyboardInterrupt:
        print("Exit")

if __name__ == '__main__':
    asyncio.run(main())