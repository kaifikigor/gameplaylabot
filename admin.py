from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import db  # импортируем нашу базу данных

router = Router()

class QuestionState(StatesGroup):
    waiting_question = State()
    waiting_option1 = State()
    waiting_option2 = State()
    waiting_option3 = State()
    waiting_option4 = State()
    waiting_correct = State()

@router.message(F.text == 'сделать новую викторину')
async def admin_start(message: types.Message, state: FSMContext):
    await state.update_data(question_number=1)
    await state.set_state(QuestionState.waiting_question)
    await message.answer("👋 Привет! Напиши текст ПЕРВОГО вопроса:")

@router.message(QuestionState.waiting_question)
async def process_question(message: types.Message, state: FSMContext):
    data = await state.get_data()
    question_num = data['question_number']
    
    await state.update_data(question_text=message.text)
    await state.set_state(QuestionState.waiting_option1)
    await message.answer(f"✅ Вопрос {question_num} принят!\n\nТеперь напиши ПЕРВЫЙ вариант ответа:")

@router.message(QuestionState.waiting_option1)
async def process_option1(message: types.Message, state: FSMContext):
    await state.update_data(option1_text=message.text)
    await state.set_state(QuestionState.waiting_option2)
    await message.answer("✅ Первый вариант принят!\n\nТеперь напиши ВТОРОЙ вариант ответа:")

@router.message(QuestionState.waiting_option2)
async def process_option2(message: types.Message, state: FSMContext):
    await state.update_data(option2_text=message.text)
    await state.set_state(QuestionState.waiting_option3)
    await message.answer("✅ Второй вариант принят!\n\nТеперь напиши ТРЕТИЙ вариант ответа:")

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
    
    # Сохраняем вопрос в базу через наш database модуль
    question_data = (
        data['question_text'],
        data['option1_text'],
        data['option2_text'],
        data['option3_text'],
        data['option4_text'],
        correct_answer
    )
    
    await db.add_question(question_data)
    
    if question_num < 5:
        next_question = question_num + 1
        await state.update_data(question_number=next_question)
        await state.set_state(QuestionState.waiting_question)
        await message.answer(f"✅ Вопрос {question_num} сохранен!\n\nНапиши текст {next_question}-го вопроса:")
    else:
        await state.clear()
        await message.answer("🎉 Все 5 вопросов успешно добавлены в базу данных!")