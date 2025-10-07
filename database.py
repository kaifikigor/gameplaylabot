from contextlib import asynccontextmanager
import aiosqlite
import asyncio

@asynccontextmanager
async def get_db():
    conn = await aiosqlite.connect('data.db')
    try:
        yield conn
    finally:
        await conn.close()

async def init():
    async with get_db() as db:
        await db.execute("""create table users(
                         id INTEGER PRIMARY KEY AUTOINCREMENT ,
                         name text,
                         time int,
                         is_admin int,
                         chat_id int
                         ) """)
async def init_db():
    async with get_db() as db:
        await db.execute("""create table questions(
                         id INTEGER PRIMARY KEY AUTOINCREMENT ,
                         question text,
                         option1 text,
                         option2 text,
                         option3 text,
                         option4 text,
                         current_question int
                         ) """)
async def add_admin(chat_id):
    async with get_db() as db:
            await db.execute('''update users set is_admin = 1 where chat_id = ?''' , [chat_id])
            await db.commit()

async def get_question():
    async with get_db() as db:
        async with db.execute(''' select * from questions ''')as cur:
            data = await cur.fetchall()
            return data
async def gget_question(question , option1 , option2 , option3 , option4 , current_question):
    async with get_db() as db:
        await db.execute('''insert into questions(question , option1 , option2 , option3 , option4 , current_question) values (? , ? , ? , ? , ? , ?)''' , [question , option1 , option2 , option3 , option4 , current_question])
        await db.commit()
async def add_user(name , chat_id):
    async with get_db() as db:
        async with db.execute('select name from users where chat_id = ? ' , [chat_id])as cur:
            data = await cur.fetchone()
            if data:
                return False
            else:
                await db.execute('''insert into users(name , chat_id) values (? , ?)''' , [name , chat_id])
                await db.commit()
                return True
async def add_point(point , chat_id):
    async with get_db() as db:
        await db.execute('''update users set point_id = ? where chat_id = ?''' , [point , chat_id])
        await db.commit()
async def delete():
    async with get_db() as db:
        await db.execute("""drop table questions""")
        await db.commit()
        await db.execute('''
                CREATE TABLE questions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    question TEXT,
                    option1 TEXT,
                    option2 TEXT,
                    option3 TEXT,
                    option4 TEXT,
                    current_question INT)''')
        await db.commit()
        await db.execute("""update users set point_id = 0""")
        await db.commit()
async def promo():
    async with get_db() as db:
        await db.execute('''
                CREATE TABLE promo(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         promo1 text,
                         promo2 text,
                         promo3 text,
                         promo4 text,
                         promo5 text,
                         promo6 text,
                         promo7 text,
                         promo8 text,
                         promo9 text,
                         promo10 text)''')
        await db.commit()
async def promo(promocod):
    async with get_db() as db:
        await db.execute('insert into promo *' , [promocod])
async def top():
    async with get_db() as db:
        async with db.execute('select name,point_id from users order by point_id desc limit 10')as db:
            data = await db.fetchall()
            return data
async def points(chat_id):
    async with get_db() as db:
        async with db.execute('select point_id from users where chat_id = ?' , [chat_id])as db:
            data = await db.fetchone()
            return data[0]
async def admins(chat_id):
    async with get_db() as db:
        async with db.execute('select is_admin from users where chat_id = ?' , [chat_id])as db:
            data = await db.fetchone()
            # print(data[0])
            return data[0]
            
# asyncio.run(get_question())