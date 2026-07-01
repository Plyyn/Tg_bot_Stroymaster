from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove,
                           InlineKeyboardMarkup, InlineKeyboardButton)


settings = InlineKeyboardMarkup(inline_keyboard = [
    [InlineKeyboardButton(text='Ремонт одной комнаты/Санузла/Частичный ремонт', callback_data='partial_repair')],
    [InlineKeyboardButton(text='Ремонт квартиры по ключ', callback_data='apartment_repair')],
    [InlineKeyboardButton(text='Ремонт коммерческого помещения', callback_data='commercial_repair')],
    [InlineKeyboardButton(text='Ремонт/Строительство частного дома', callback_data='private_house_repair')],
    [InlineKeyboardButton(text='Работы по электрике/сантехнике', callback_data='electrics_plumbing')],
    [InlineKeyboardButton(text='Связаться с оператором', callback_data='contact_operator')],

])

operator = InlineKeyboardMarkup(inline_keyboard = [
    [InlineKeyboardButton(text='Запросить звонок', callback_data='request_call')],
])

keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📞 Отправить номер", request_contact=True)]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )