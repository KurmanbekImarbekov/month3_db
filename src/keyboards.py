from aiogram.types import ReplyKeyboardRemove, InlineKeyboardButton, InlineKeyboardMarkup


remove_reply_buttons = ReplyKeyboardRemove()


inline_buttons = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Начать игру", callback_data="start_quiz")],
    [InlineKeyboardButton(text="Наш сайт", url="https://geeks.kg")]
])

start_button = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Начать игру", callback_data="start_quiz")]
])

again_buttons = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Сыграть снова", callback_data="start_quiz")]
])
