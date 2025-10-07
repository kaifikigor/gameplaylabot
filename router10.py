import json
from aiogram import Router, types, F
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from aiogram.types import Message , CallbackQuery
from aiogram.filters import Command 
from aiogram.fsm.context import FSMContext 
from database import add_user , get_question , add_point , top , points
from ka import vopros
import time
router = Router()
@router.message(Command('start'))
async def message(message:Message , state:FSMContext):
    buttons = [
    [
        types.KeyboardButton(text='сыграть в викторину!'),
        types.KeyboardButton(text='рейтинг игроков'),
        types.KeyboardButton(text='как начать играть?')        
    ]        ]
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )
    await message.answer(f'Привет {message.from_user.first_name} Добро пожаловать что сегодня поделаем?' , reply_markup=keyboard)
    await add_user(message.from_user.first_name , message.chat.id)
@router.message(F.text == 'как начать играть?')
async def message(message:Message , state:FSMContext):
    await message.answer('<b>🎮 Как играть в нашу викторину?</b>\n<b>Цель:</b> Каждый день отвечать на 5 вопросов, набирать очки и попасть в Топ-10, чтобы получить приз!\n<b>Правила игры:</b>\n<b>Доступность:</b> Игра обновляется <b>один раз в день.</b> Соответственно, сыграть и побороться за место в таблице лидеров можно тоже <b>один раз в сутки.</b>\n<b>Процесс:</b> В день старта игры вы получаете 5 вопросов с четырьмя вариантами ответа. Ваша задача — выбрать правильный ответ как можно <b>быстрее</b>.\n<b>Подсчёт очков:</b>\nЗа каждый правильный ответ начисляется <b>100 баллов.</b>\n<b>Ваш финальный счёт</b> — это сумма баллов, поделённая на затраченное время (в секундах). Чем быстрее вы отвечаете, <b>тем выше ваш результат!</b>\n<b>Максимально можно набрать 500 баллов</b> за все правильные ответы.\n<b>Таблица лидеров:</b> В любой момент вы можете посмотреть текущие результаты дня. В конце дня Топ-10 игроков получают <b>промокоды</b> на призы, после чего таблица обнуляется для нового игрового дня.\nЧтобы присоединиться, просто нажмите сыграть в викторину и ждите начала следующей игры! Удачи! 🚀')
@router.message(F.text == 'сыграть в викторину!')
async def message(message:Message , state:FSMContext):
    game1 =await state.get_data()
    pointt = await points(message.chat.id)
    data1 = await get_question()
    if pointt == 0 and game1.get('game') == 1 and data1:
        await state.update_data(point = 0)
        buttons = [
        [
            types.KeyboardButton(text="1." + data1[0][2]),
            types.KeyboardButton(text="2." + data1[0][3]),
            types.KeyboardButton(text="3." + data1[0][4]),  
            types.KeyboardButton(text="4." + data1[0][5])     
        ]        ]
        keyboard = types.ReplyKeyboardMarkup(
            keyboard=buttons,
            resize_keyboard=True
        )
        await message.answer(f'{data1[0][1]}' , reply_markup=keyboard)
        await state.update_data(time1 = round(time.time()))
        await state.set_state(vopros.vopros1)
    else:
        await message.answer('вы уже играли в викторину или она остановлена!')

    
@router.message(vopros.vopros1)
async def message(message:Message , state:FSMContext):
    data1 = await get_question()
    if int(message.text.split(".")[0]) == data1[0][6]:
        point1 = await state.get_data()
        point2 = point1['point'] + 100
        await state.update_data(point = point2)
        await message.answer('Правильно +1 балл')
    else:
        await message.answer('Неправильно')
    buttons = [
    [
        types.KeyboardButton(text="1." + data1[1][2]),
        types.KeyboardButton(text="2." + data1[1][3]),
        types.KeyboardButton(text="3." + data1[1][4]),  
        types.KeyboardButton(text="4." + data1[1][5])     
    ]        ]
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )
    await message.answer(f'{data1[1][1]}' , reply_markup=keyboard)
    await state.set_state(vopros.vopros2)
@router.message(vopros.vopros2)
async def message(message:Message , state:FSMContext):
    data1 = await get_question()
    if int(message.text.split(".")[0]) == data1[1][6]:
        point1 = await state.get_data()
        point2 = point1['point'] + 100
        await state.update_data(point = point2)
        await message.answer('Правильно +1 балл')
    else:
        await message.answer('Неправильно')
    buttons = [
    [
        types.KeyboardButton(text="1." + data1[2][2]),
        types.KeyboardButton(text="2." + data1[2][3]),
        types.KeyboardButton(text="3." + data1[2][4]),  
        types.KeyboardButton(text="4." + data1[2][5])     
    ]        ]
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )
    await message.answer(f'{data1[2][1]}' , reply_markup=keyboard)
    await state.set_state(vopros.vopros3)
@router.message(vopros.vopros3)
async def message(message:Message , state:FSMContext):
    data1 = await get_question()
    if int(message.text.split(".")[0]) == data1[2][6]:
        point1 = await state.get_data()
        point2 = point1['point'] + 100
        await state.update_data(point = point2)
        await message.answer('Правильно +1 балл')
    else:
        await message.answer('Неправильно')
    buttons = [
    [
        types.KeyboardButton(text="1." + data1[3][2]),
        types.KeyboardButton(text="2." + data1[3][3]),
        types.KeyboardButton(text="3." + data1[3][4]),  
        types.KeyboardButton(text="4." + data1[3][5])     
    ]        ]
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )
    await message.answer(f'{data1[3][1]}' , reply_markup=keyboard)
    await state.set_state(vopros.vopros4)
@router.message(vopros.vopros4)
async def message(message:Message , state:FSMContext):
    data1 = await get_question()
    if int(message.text.split(".")[0]) == data1[3][6]:
        point1 = await state.get_data()
        point2 = point1['point'] + 100
        await state.update_data(point = point2)
        await message.answer('Правильно +1 балл')
    else:
        await message.answer('Неправильно')
    buttons = [
    [
        types.KeyboardButton(text="1." + data1[4][2]),
        types.KeyboardButton(text="2." + data1[4][3]),
        types.KeyboardButton(text="3." + data1[4][4]),  
        types.KeyboardButton(text="4." + data1[4][5])     
    ]        ]
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )
    await message.answer(f'{data1[4][1]}' , reply_markup=keyboard)
    await state.set_state(vopros.vopros5)
@router.message(vopros.vopros5)
async def message(message:Message , state:FSMContext):
    data1 = await get_question()
    point1 = await state.get_data()
    if int(message.text.split(".")[0]) == data1[1][6]:
        point2 = point1['point'] + 100
        await state.update_data(point = point2)
        await message.answer('Правильно +1 балл')
    else:
        await message.answer('Неправильно')
    time1 = await state.get_data()
    time2 = round(time.time())
    time3 = time2 - time1.get('time1')
    if point2 != 0:
        ded = round(point2 / time3)
    else:
        ded = 0
    await add_point(ded , message.chat.id)
    await message.answer(f'ваши ответы приняты! вы набрали {ded} очков и вы проходили викторину {time3} секунд' , reply_markup=types.ReplyKeyboardRemove())
    await state.clear()
    
@router.message(F.text == 'рейтинг игроков')
async def message(message:Message , state:FSMContext):
    data = await top()
    l = ''
    for i in data:
        l += f'{i[0]} {i[1]}\n'
    await message.answer(f'ТОП ИГРОКОВ:\n{l}')