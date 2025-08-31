from aiogram import Bot, types, Dispatcher
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils import executor
import time
from dotenv import load_dotenv
import os


import sqlite3

bot = Bot(token=os. getenv('TOKEN'))
dp = Dispatcher(bot)


conn = sqlite3.connect('data.db')
cur = conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS users(
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            state TEXT)
''')
def get_direction_keyboard():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(
        KeyboardButton('/start'),
    )
    return  kb

@dp.message_handler(commands=['start'])
async def start_game(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username or 'ГАВНО БЕЗ ЮЗЕР НАМЕ'

    cur.execute('INSERT OR IGNORE INTO users(user_id,username,state) VALUES (?,?,?)', 
               (user_id, username, 'start'))
    conn.commit()
    
    await message.answer('''Добрый день! Предлагаю вам решить здание для учеников закончивших 3 класс''',reply_markup=get_direction_keyboard())
    await message.answer_photo(types.InputFile('head.png'))
    time.sleep(3)
    await message.answer('''Давайте начнём с примеров ''',reply_markup=get_direction_keyboard())
    await message.answer_photo(types.InputFile('примеры.png'))
    await message.answer('''Начнём...''',reply_markup=get_direction_keyboard())
    time.sleep(3)
    await message.answer('''5 * 18 - 4 * 15 = ?''',reply_markup=get_direction_keyboard())
    
@dp.message_handler()
async def handl_action(message: types.Message):
    user_id = message.from_user.id
    text = message.text
    
    cur.execute('SELECT state FROM users WHERE user_id = ?',(user_id,))
    result = cur.fetchone()
    state = result[0] if result else 'start'
    
    if state == 'start':
        
        if text == '30':
            await message.answer('Правильно!\n 96 : 3 + 3: '),
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('2', user_id))
        else:
            
            
            await message.answer('Неправильно! Вот подсказка: сначала выполните умножение, потом вычитание.')
            await message.answer('5 * 18 - 4 * 15 = ?')
            
            
            
    elif state == '2':
        if text == '35':
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('3', user_id))
            await message.answer('Правильно!\n 800 : 2 + 50:'),
        else:
            
            await message.answer('Неправильно! Вот подсказка: сначала выполните деление, потом вычитание.')
            await message.answer('96 : 3 + 3: ')
           
    elif state == '3':
        if text == '450':
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('4', user_id))
            await message.answer('Правильно!\n 470 - 200 * 2: '),
        else:
            
            
            await message.answer('Неправильно! Вот подсказка: сначала выполните деление, потом вычитание.')
            await message.answer('800 : 2 + 50: ')
            
            
    elif state == '4':
        if text == '70':
            await message.answer('Правильно!\n 200 * 3 + 70: '),
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('5', user_id))
        else:
            
            
            await message.answer('Неправильно! Вот подсказка: сначала выполните деление, потом вычитание.')
            await message.answer('470 - 200 * 2: ')
            
            
    elif state == '5':
        if text == '670':
            await message.answer('''Ты прошёл все примеры, ты молодец у тебя хорошо получается .
                                 Давай поработаем с тестом кто то стёр буквы и тебе нужно их востановить''',reply_markup=get_direction_keyboard())
            await message.answer_photo(types.InputFile('весь текст.png'))
            time.sleep(3)
            await message.answer('Давай начнём со слова:\n у_кой'),
            return cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('PP', user_id))
        
    elif state == 'PP':
        
        if text == 'з':
            await message.answer('Правильно!\n Тр_пинке'),
            await message.answer_photo(types.InputFile('1.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('A', user_id))
        else:
            
            
            
            await message.answer('Неправильно!')
            await message.answer('у_кой')
            
            
            
    elif state == 'A':
        if text == 'о':
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('B', user_id))
            await message.answer('Правильно!\n вых_жу'),
            await message.answer_photo(types.InputFile('2.png'))
        else:
            
            await message.answer('Неправильно!')
            await message.answer('Тр_пинке')
           
    elif state == 'B':
        if text == 'о':
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('C', user_id))
            await message.answer('Правильно!\n п_ляну'),
            await message.answer_photo(types.InputFile('3.png'))
        else:
            
            
            await message.answer('Неправильно!')
            await message.answer('вых_жу')
            
            
    elif state == 'C':
        if text == 'о':
            await message.answer('Правильно!\n р_бине'),
            await message.answer_photo(types.InputFile('4.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('T', user_id))
        else:
            
            
            await message.answer('Неправильно!')
            await message.answer('п_ляну')
            
            
    elif state == 'T':
        if text == 'я':
            await message.answer('Правильно!\n пок_залась'),
            await message.answer_photo(types.InputFile('5.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('ZZ', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('р_бине')
            
            
    elif state == 'ZZ':
        if text == 'а':
            await message.answer('Правильно!\n др_здов'),
            await message.answer_photo(types.InputFile('6.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('EZ', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('пок_залась')
            
            
    elif state == 'EZ':
        if text == 'о':
            await message.answer('Правильно!\n Поз_ней'),
            await message.answer_photo(types.InputFile('7.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('RZ', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('др_здов')
            
            
            
    elif state == 'RZ':
        if text == 'д':
            await message.answer('Правильно!\n По_вляются'),
            await message.answer_photo(types.InputFile('8.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('HZ', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('Поз_ней')
            
            
         
    elif state == 'HZ':
        if text == 'я':
            await message.answer('Правильно!\n заброше__ый'),
            await message.answer_photo(types.InputFile('9.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('YZ', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('По_вляются')
                        
                        
         
    elif state == 'YZ':
        if text == 'нн':
            await message.answer('Правильно!\n са_'),
            await message.answer_photo(types.InputFile('10.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('DZ', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('заброше__ый')
                        
                        
    elif state == 'DZ':
        if text == 'д':
            await message.answer('Правильно!\n Д_ревья'),
            await message.answer_photo(types.InputFile('11.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('JZ', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('са_')
                        
    elif state == 'JZ':
        if text == 'е':
            await message.answer('Правильно!\n выр_дились'),
            await message.answer_photo(types.InputFile('12.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('PZ', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('Д_ревья')
            
            
                        
    elif state == 'PZ':
        if text == 'я':
            await message.answer('Правильно!\n пл_дов'),
            await message.answer_photo(types.InputFile('13.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('QZ', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('выр_дились')
            
            
                        
    elif state == 'QZ':
        if text == 'о':
            await message.answer('Правильно!\n ш_гал'),
            await message.answer_photo(types.InputFile('14.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('M', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('пл_дов')
            
                        
    elif state == 'M':
        if text == 'а':
            await message.answer('Правильно!\n Мя_кими'),
            await message.answer_photo(types.InputFile('15.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('HH', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('ш_гал')
            
            
                            
    elif state == 'HH':
        if text == 'г':
            await message.answer('Правильно!\n л_сной'),
            await message.answer_photo(types.InputFile('16.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('ii', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('Мя_кими')
            
                                
    elif state == 'ii':
        if text == 'е':
            await message.answer('Правильно!\n в_ликан'),
            await message.answer_photo(types.InputFile('17.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('oo', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('л_сной')
            
    elif state == 'oo':
        if text == 'и':
            await message.answer('Правильно!\n з_хватывал'),
            await message.answer_photo(types.InputFile('18.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('p', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('в_ликан')
            
            
            
    elif state == 'p':
        if text == 'а':
            await message.answer('Правильно!\n с_едал'),
            await message.answer_photo(types.InputFile('19.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('qq', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('з_хватывал')
            
    elif state == 'qq':
        if text == 'ъ':
            await message.answer('Правильно!'),
            await message.answer_photo(types.InputFile('20.png'))
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('ooo', user_id))
        else:
            
            
            await message.answer('Неправильно! ')
            await message.answer('с_едал')
            
    elif state == 'ooo':
        
            await message.answer('Наконец мы закончили')
            await message.answer('Ты огромный молодец ведь справился почти со всем листом👍')
            time.sleep(3)
            await message.answer_photo(types.InputFile('задача.png'))
            await message.answer('Рабочие собрали в теплице 900кг овощей 425 кг огурцов, 147 помидоров а остольное перец. Сколько килограммов перца собрали рабочие? '),
            cur.execute('UpDATE users SET state = ? WHERe user_id = ?', ('I', user_id))
            
    elif state == 'I':
        
        if text == '328':
            await message.answer('Правильно! Моодец ты справился со всеми заданиями, а у нас получилось вот так:'),
            await message.answer_photo(types.InputFile('Конец.jpg'))
                
        else:
                
                
            await message.answer('Неправильно!')
            await message.answer('Рабочие собрали в теплице 900кг овощей 425 кг огурцов, 147 помидоров а остольное перец. Сколько килограммов перца собрали рабочие?')

    conn.commit


    



                
executor.start_polling(dp)