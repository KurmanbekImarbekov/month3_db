from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from src.keyboards import (
    remove_reply_buttons,
    start_button,
    inline_buttons,
    again_buttons,
)
from db.users import create_user, update_user_username, delete_user, get_user
from db.results import get_score, save_result, get_hardest_question, get_top_users
from db.questions import get_all_questions

router = Router()


class Quiz(StatesGroup):
    waiting_answer = State()


@router.message(CommandStart())
async def cmd_start(message: Message):
    user = create_user(
        telegram_id=message.from_user.id, username=message.from_user.full_name
    )
    await message.answer(
        f"Привет, {message.from_user.full_name}! Я твой бот.",
        reply_markup=remove_reply_buttons,
    )
    await message.answer("Викторина", reply_markup=start_button)
    print(f"команду старт вызвал пользователь {message.from_user.full_name}")


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "/start - приветствие по имени\n"
        "/help - показать команды\n"
        "/score - показать счет\n"
        "/stats - статистика викторины",
        reply_markup=inline_buttons,
    )


@router.message(Command("stats"))
async def cmd_stats(message: Message):
    hardest = get_hardest_question()
    top_users = get_top_users()
    if hardest:
        question_stats = (
            f"Самый сложный вопрос: {hardest['question_text']}\n"
            f"Правильных ответов: {hardest['correct']} из {hardest['attempts']}"
        )
    else:
        question_stats = "Пока нет ответов на вопросы."

    if top_users:
        ranking = "\n".join(
            f"{place}. {user['username'] or 'Пользователь'} — {user['correct']} правильных"
            for place, user in enumerate(top_users, start=1)
        )
        users_stats = f"Топ пользователей:\n{ranking}"
    else:
        users_stats = "Пока нет результатов пользователей."
    await message.answer(f"{question_stats}\n\n{users_stats}")


@router.message(Command("score"))
async def cmd_score(message: Message):
    user = get_user(telegram_id=message.from_user.id)
    if not user:
        await message.answer("Сначала старт нажми")
        return
    data = get_score(user_id=user["id"])
    await message.answer(f"Твой счет: {data['correct']}/{data['total']}")


@router.message(Command("rename"))
async def cmd_rename(message: Message):
    update_user_username(message.from_user.id, "Имарбеков")
    await message.answer("Команда выполнена")


@router.message(Command("del"))
async def cmd_del(message: Message):
    delete_user(message.from_user.id)
    await message.answer("Команда выполнена")


# FSM
# Старт викторины по инлайн кнопке


@router.callback_query(F.data == "start_quiz")
async def quiz_start(callback: CallbackQuery, state: FSMContext):
    await callback.answer("Начинаем игру!!!", show_alert=True)
    questions = get_all_questions()
    if not questions:
        await callback.message.answer("Пока нет вопросов для викторины.")
        return
    await state.update_data(index=0, score=0)  # сохраняю прогресс
    await state.update_data(questions=questions)
    await state.set_state(Quiz.waiting_answer)  # присвоение состояние
    await callback.message.answer(f"Вопрос 1: {questions[0]['question_text']}")


@router.message(Quiz.waiting_answer, F.text)
async def handle_message(message: Message, state: FSMContext):
    data = await state.get_data()
    index = data["index"]
    score = data["score"]
    questions = data["questions"]

    question = questions[index]
    correct_answer = question["correct_answer"]
    is_correct = message.text.strip().lower() == correct_answer.strip().lower()
    user = get_user(telegram_id=message.from_user.id)
    if user:
        save_result(user["id"], question["id"], is_correct)
    if is_correct:
        score += 1
        await message.answer("Правильно! +1")
    else:
        await message.answer(f"Неверно. Правильный ответ: {correct_answer}")

    index += 1
    if index >= len(questions):
        await state.clear()
        await message.answer(
            f"Конец! Счет: {score}/{len(questions)}", reply_markup=again_buttons
        )
    else:
        await state.update_data(index=index, score=score)
        await message.answer(f"Вопрос {index + 1}: {questions[index]['question_text']}")


@router.message(Quiz.waiting_answer)
async def ask_for_text(message: Message):
    await message.answer("Напиши ответ текстом.")


@router.message(F.text.lower() == "группа")
async def cmd_group(message: Message):
    await message.answer("Твоя группа 72-1!")


@router.message(F.text == "Корзина")
async def cmd_group(message: Message):
    await message.answer("Вот твоя корзина! ЛОВИ")


# Эхо — повторяем любое сообщение (ВСЕГДА последний!)
@router.message()
async def echo(message: Message):
    await message.answer(f"Ты написал: {message.text}")
