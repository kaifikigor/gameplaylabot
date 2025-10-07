from database import add_admin , gget_question , delete , promo , admins
from ka import QuestionState , promo
from aiogram import Router, types, F
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from aiogram.types import Message , CallbackQuery
from aiogram.filters import Command 
from aiogram.fsm.context import FSMContext 
import sqlite3
router = Router()
@router.message(Command('admin'))

async def message(message:Message , state:FSMContext):
    if message.text == '/admin keds':
        await message.answer('добро пожаловать админ! Чем займемся?')
        buttons = [
            [
                types.KeyboardButton(text='сделать новую викторину'),
                types.KeyboardButton(text='конец дня'),
            ]
        ]
        keyboard = types.ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True)
        await message.answer('напомню что есть комманды /startgame и /stopgame' , reply_markup=keyboard)
        await add_admin(message.chat.id)
    else:
        await message.answer('Пароль неверный!')

@router.message(F.text == 'сделать новую викторину')
async def admin_start(message: types.Message, state: FSMContext):
    adminn = await admins(message.chat.id)
    if adminn == 1:
        await state.update_data(question_number=1)
        await state.set_state(QuestionState.waiting_question)
        await message.answer("👋 Привет! Напиши текст ПЕРВОГО вопроса:")

@router.message(QuestionState.waiting_question)
async def process_question(message: types.Message, state: FSMContext):
    data = await state.get_data()
    question_num = data['question_number']
    
    await state.update_data(question_text=message.text)
    await state.set_state(QuestionState.waiting_option1)
    await message.answer(f"✅ Вопрос {question_num} принят!\n\nТеперь напиши ПЕРВЫЙ вариант ответa:")

@router.message(QuestionState.waiting_option1)
async def process_option1(message: types.Message, state: FSMContext):
    await state.update_data(option1_text=message.text)
    await state.set_state(QuestionState.waiting_option2)
    await message.answer("✅ Первый вариант принят!\n\nТеперь напиши ВТОРОЙ вариант ответa:")

@router.message(QuestionState.waiting_option2)
async def process_option2(message: types.Message, state: FSMContext):
    await state.update_data(option2_text=message.text)
    await state.set_state(QuestionState.waiting_option3)
    await message.answer("✅ Второй вариант принят!\n\nТеперь напиши ТРЕТИЙ вариант ответa:")

@router.message(QuestionState.waiting_option3)
async def process_option3(message: types.Message, state: FSMContext):
    await state.update_data(option3_text=message.text)
    await state.set_state(QuestionState.waiting_option4)
    await message.answer("✅ Третий вариант принят!\n\nТеперь напиши ЧЕТВЕРТЫЙ вариант ответa:")

@router.message(QuestionState.waiting_option4)
async def process_option4(message: types.Message, state: FSMContext):
    data = await state.get_data()
    question_num = data['question_number']
    
    await state.update_data(option4_text=message.text)
    await state.set_state(QuestionState.waiting_correct)
    
    await message.answer(
        f"✅ Все варианты для вопроса {question_num} приняты!\n\n"
        f"1. {data['option1_text']}\n"
        f"2. {data['option2_text']}\n"
        f"3. {data['option3_text']}\n"
        f"4. {message.text}\n\n"
        f"Теперь напиши номер правильного ответа (1, 2, 3 или 4):"
    )

@router.message(QuestionState.waiting_correct)
async def process_correct_answer(message: types.Message, state: FSMContext):
    if message.text not in ['1', '2', '3', '4']:
        await message.answer("❌ Нужно ввести число от 1 до 4!")
        return
    
    data = await state.get_data()
    question_num = data['question_number']
    correct_answer = int(message.text)
    
    # Сохраняем вопрос в базу через переданную функцию
    question_data = (
        data['question_text'],
        data['option1_text'],
        data['option2_text'],
        data['option3_text'],
        data['option4_text'],
        correct_answer
    )
    await gget_question(*question_data)
    if question_num < 5:
        next_question = question_num + 1
        await state.update_data(question_number=next_question)
        await state.set_state(QuestionState.waiting_question)
        await message.answer(f"✅ Вопрос {question_num} сохранен!\n\nНапиши текст {next_question}-го вопроса:")
    else:
        await state.clear()
        await message.answer("🎉 Все 5 вопросов успешно добавлены в базу данных!")
@router.message(F.text == 'конец дня')
async def process_correct_answer(message: types.Message, state: FSMContext):
    adminn = await admins(message.chat.id)
    if adminn == 1:
        await delete()
        await message.answer('конец дня успешен!')

@router.message(F.text == 'написать новые промокоды')
async def admin_start(message: types.Message, state: FSMContext):
    adminn = await admins(message.chat.id)
    if adminn == 0:
            await message.answer('напиши 1 промокод:')
            await state.set_state(promo.promo1)
@router.message(promo.promo1)
async def admin_start(message: types.Message, state: FSMContext):
    promo[1](message.text)
    await message.answer('напиши 2 промокод:')
    await state.set_state(promo.promo2)
@router.message(promo.promo2)
async def admin_start(message: types.Message, state: FSMContext):
    promo[2](message.text)
    await message.answer('напиши 3 промокод:')
    await state.set_state(promo.promo3)
@router.message(promo.promo3)
async def admin_start(message: types.Message, state: FSMContext):
    promo[3](message.text)
    await message.answer('напиши 4 промокод:')
    await state.set_state(promo.promo4)
@router.message(promo.promo4)
async def admin_start(message: types.Message, state: FSMContext):
    promo[4](message.text)
    await message.answer('напиши 5 промокод:')
    await state.set_state(promo.promo5)
@router.message(promo.promo5)
async def admin_start(message: types.Message, state: FSMContext):
    promo[5](message.text)
    await message.answer('напиши 6 промокод:')
    await state.set_state(promo.promo6)
@router.message(promo.promo6)
async def admin_start(message: types.Message, state: FSMContext):
    promo[6](message.text)
    await message.answer('напиши 7 промокод:')
    await state.set_state(promo.promo7)
@router.message(promo.promo7)
async def admin_start(message: types.Message, state: FSMContext):
    promo[7](message.text)
    await message.answer('напиши 8 промокод:')
    await state.set_state(promo.promo8)
@router.message(promo.promo8)
async def admin_start(message: types.Message, state: FSMContext):
    promo[8](message.text)
    await message.answer('напиши 9 промокод:')
    await state.set_state(promo.promo9)
@router.message(promo.promo9)
async def admin_start(message: types.Message, state: FSMContext):
    promo[9](message.text)
    await message.answer('напиши 10 промокод:')
    await state.set_state(promo.promo10)
@router.message(promo.promo10)
async def admin_start(message: types.Message, state: FSMContext):
    promo[10](message.text)
    await message.answer('Спасибо за ваши промокоды! они добавлены в базу данных и будут отправлены 10 лучшим игрокам')

@router.message(Command('startgame'))
async def process_correct_answer(message: types.Message, state: FSMContext):
    adminn = await admins(message.chat.id)
    if adminn == 1:
        game1 = await state.get_data()
        if game1.get('game') == 1:
            await message.answer('игра уже была запущена если вам надо ее остановить есть команда /stopgame ')
        else:
            await state.update_data(game = 1)
            await message.answer("игра успешно началась!")

@router.message(Command('stopgame'))
async def process_correct_answer(message: types.Message, state: FSMContext):
    adminn = await admins(message.chat.id)
    if adminn == 1:
        game1 = await state.get_data()
        if game1.get('game') == 0:
            await message.answer('игра уже была остановлена если вам надо ее запустить есть команда /startgame ')
        else:
            await state.update_data(game = 0)
            await message.answer("игра успешно остановлена!")