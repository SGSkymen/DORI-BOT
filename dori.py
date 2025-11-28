import asyncio,random,sqlite3,logging
from contextlib import asynccontextmanager
from datetime import datetime
from io import BytesIO
from hashlib import sha256
from typing import Dict,List,Optional,Tuple
from aiogram import Bot,Dispatcher,types,F
from aiogram.filters import CommandStart,Command
from aiogram.types import InlineKeyboardMarkup,InlineKeyboardButton,BufferedInputFile,Message,CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from PIL import Image,ImageDraw,ImageFont

logging.basicConfig(level=logging.INFO,format='%(asctime)s-%(name)s-%(levelname)s-%(message)s')
l=logging.getLogger(__name__)

class C:
    T="7532386459:AAFTsZ_myzs-tnnHJliD1W3FBhMARWlEgx4"
    D=r"C:\Users\Пользователь\Desktop\test.db"
    F="arial.ttf"
    L={
        1:{"n":"Начинающий","w":5,"m":1,"c":(240,240,240)},
        2:{"n":"Средний","w":10,"m":1.5,"c":(220,240,220)},
        3:{"n":"Продвинутый","w":15,"m":2,"c":(220,220,240)}}
    W={
        "apple":"яблоко","house":"дом","dog":"собака","cat":"кошка","book":"книга","pen":"ручка",
        "sun":"солнце","moon":"луна","tree":"дерево","water":"вода","happy":"счастливый","run":"бежать",
        "blue":"синий","fast":"быстрый","song":"песня","computer":"компьютер","language":"язык",
        "learning":"обучение","knowledge":"знание","education":"образование"}

b=Bot(token=C.T,default=DefaultBotProperties(parse_mode=ParseMode.HTML))
d=Dispatcher(storage=MemoryStorage())

class S100(StatesGroup):
    w101=State()
    w102=State()
    w103=State()

class S200(StatesGroup):
    w201=State()

class S300(StatesGroup):
    w301=State()
    w302=State()

class D100:
    def __init__(self,f:str):
        self.f=f
        self._i()
    
    def _i(self):
        with sqlite3.connect(self.f)as c:
            e=c.cursor()
            e.execute("""
                CREATE TABLE IF NOT EXISTS u100(
                    i INTEGER PRIMARY KEY AUTOINCREMENT,
                    u101 INTEGER UNIQUE,
                    u102 TEXT,
                    s201 INTEGER DEFAULT 0,
                    a201 INTEGER DEFAULT 0,
                    l201 INTEGER DEFAULT 1,
                    w201 INTEGER DEFAULT 0,
                    r201 TEXT DEFAULT CURRENT_TIMESTAMP,
                    a202 TEXT DEFAULT CURRENT_TIMESTAMP)""")
            e.execute("""
                CREATE TABLE IF NOT EXISTS a100(
                    i INTEGER PRIMARY KEY AUTOINCREMENT,
                    u101 INTEGER UNIQUE,
                    l101 TEXT UNIQUE,
                    p101 TEXT,
                    r101 TEXT CHECK(r101 IN('student','teacher')),
                    FOREIGN KEY(u101)REFERENCES u100(u101)ON DELETE CASCADE)""")
            e.execute("""
                CREATE TABLE IF NOT EXISTS w100(
                    i INTEGER PRIMARY KEY AUTOINCREMENT,
                    u101 INTEGER,
                    w101 TEXT,
                    c201 INTEGER,
                    d201 TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY(u101)REFERENCES u100(u101)ON DELETE CASCADE)""")
            e.execute("CREATE INDEX IF NOT EXISTS i101 ON w100(u101)")
            e.execute("CREATE INDEX IF NOT EXISTS i102 ON w100(d201)")
            c.commit()
    
    @asynccontextmanager
    async def g(self):
        c=sqlite3.connect(self.f)
        try:yield c
        except Exception as e:
            c.rollback()
            l.error(f"Database error:{e}")
            raise
        finally:c.close()
    
    async def e(self,q:str,p:tuple=())->bool:
        async with self.g()as c:
            e=c.cursor()
            e.execute(q,p)
            c.commit()
            return True
    
    async def f1(self,q:str,p:tuple=()):
        async with self.g()as c:
            e=c.cursor()
            e.execute(q,p)
            return e.fetchone()
    
    async def fA(self,q:str,p:tuple=()):
        async with self.g()as c:
            e=c.cursor()
            e.execute(q,p)
            return e.fetchall()

class U100:
    def __init__(self,d:D100):
        self.d=d
    
    async def g(self,u:int)->Optional[dict]:
        r=await self.d.f1("""
            SELECT u.u101,u.u102,u.s201,u.a201,u.l201,u.w201,u.r201,a.r101
            FROM u100 u
            LEFT JOIN a100 a ON u.u101=a.u101
            WHERE u.u101=?""",(u,))
        if r:
            return{"u101":r[0],"u102":r[1],"s201":r[2],"a201":r[3],"l201":r[4],"w201":r[5],"r201":r[6],"r101":r[7]}
        return None
    
    async def c(self,u:int,n:str,l:str,p:str,r:str)->bool:
        try:
            async with self.d.g()as c:
                e=c.cursor()
                e.execute("INSERT INTO u100(u101,u102,a202)VALUES(?,?,?)",(u,n,datetime.now().isoformat()))
                e.execute("INSERT INTO a100(u101,l101,p101,r101)VALUES(?,?,?,?)",(u,l,p,r))
                c.commit()
                return True
        except sqlite3.IntegrityError:
            l.warning(f"User{u}already exists")
            return False
    
    async def u(self,u:int,s:int=0,w:int=0)->bool:
        q="UPDATE u100 SET s201=s201+?,w201=w201+?,a201=a201+1,a202=?WHERE u101=?"
        return await self.d.e(q,(s,w,datetime.now().isoformat(),u))
    
    async def a(self,u:int,w:str,c:bool)->bool:
        q="INSERT INTO w100(u101,w101,c201)VALUES(?,?,?)"
        return await self.d.e(q,(u,w,int(c)))

class I100:
    @staticmethod
    def g(w:str,l:int)->BufferedInputFile:
        c=C.L.get(l,{}).get("c",(240,240,240))
        i=Image.new('RGB',(500,250),color=c)
        d=ImageDraw.Draw(i)
        try:
            f=40+l*8
            t=ImageFont.truetype(C.F,f)
        except IOError:
            l.warning("Default font not found,using built-in font")
            t=ImageFont.load_default()
        d.rectangle([10,10,490,240],outline="black",width=2)
        b=d.textbbox((0,0),w,font=t)
        x=(500-(b[2]-b[0]))/2
        y=(250-(b[3]-b[1]))/2
        d.text((x,y),w,fill="black",font=t)
        o=BytesIO()
        i.save(o,format='PNG')
        o.seek(0)
        return BufferedInputFile(o.getvalue(),filename="word.png")

class W100:
    def __init__(self):
        self.t=C.W
        self.w=list(self.t.keys())
    
    def r(self,l:int)->str:
        m=min(3+l,6)
        f=[w for w in self.w if len(w)>=m]
        return random.choice(f if f else self.w)
    
    def g(self,w:str)->Optional[str]:
        return self.t.get(w.lower())
    
    def v(self,w:str,t:str)->bool:
        c=self.g(w)
        return c and c.lower()==t.lower().strip()
    
    def a(self,e:str,r:str)->bool:
        e=e.lower().strip()
        r=r.lower().strip()
        if e in self.t:return False
        self.t[e]=r
        self.w.append(e)
        return True

d100=D100(C.D)
u100=U100(d100)
i100=I100()
w100=W100()

class K:
    @staticmethod
    def a()->InlineKeyboardMarkup:
        return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="🔑 Войти",callback_data="l101")],[InlineKeyboardButton(text="👤 Зарегистрироваться",callback_data="r101")]])
    
    @staticmethod
    def m(r:str='student')->InlineKeyboardMarkup:
        b=[[InlineKeyboardButton(text="Начать тест",callback_data="t201")],[InlineKeyboardButton(text="📊 Статистика",callback_data="s201")],[InlineKeyboardButton(text="ℹ️ Помощь",callback_data="h101")]]
        if r=='teacher':b.insert(0,[InlineKeyboardButton(text="📝 Добавить слово",callback_data="w301"),InlineKeyboardButton(text="👥 Статистика учеников",callback_data="s202")])
        return InlineKeyboardMarkup(inline_keyboard=b)
    
    @staticmethod
    def t()->InlineKeyboardMarkup:
        return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="⏭ Пропустить",callback_data="s203")],[InlineKeyboardButton(text="🔙 Назад",callback_data="b101")]])
    
    @staticmethod
    def r()->InlineKeyboardMarkup:
        return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Попробовать снова",callback_data="r201")],[InlineKeyboardButton(text="⏭ Следующее слово",callback_data="n201")],[InlineKeyboardButton(text="🔙 Назад",callback_data="b101")]])
    
    @staticmethod
    def rs()->InlineKeyboardMarkup:
        return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="👨‍🎓 Ученик",callback_data="rs101"),InlineKeyboardButton(text="👨‍🏫 Преподаватель",callback_data="rt101")]])

@dp.message(CommandStart())
async def c_s(m:Message,s:FSMContext):
    await s.clear()
    u=m.from_user.id
    us=await u100.g(u)
    if us:
        r=us.get('r101','student')
        t=f"👋 Добро пожаловать назад,{'преподаватель'if r=='teacher'else'ученик'}!"
        await m.answer(t,reply_markup=K.m(r))
    else:
        t="🏆 Добро пожаловать в English Trainer!\n\nЭто бот для изучения английских слов с помощью визуальных карточек. Для начала работы необходимо авторизоваться."
        await m.answer(t,reply_markup=K.a())

@dp.message(Command("help"))
async def c_h(m:Message,s:FSMContext):
    await s.clear()
    t="📚 <b>English Trainer - Помощь</b>\n\n<b>Основные функции:</b>\n• Изучение английских слов по карточкам\n• Автоматическая подборка слов по уровню\n• Статистика прогресса\n• Система уровней и очков\n\n👨‍🏫 <b>Для преподавателей:</b>\n• Добавление новых слов\n• Просмотр статистики учеников\n\n⚡ <b>Команды:</b>\n/start - Главное меню\n/help - Эта справка\n/stats - Ваша статистика\n\nУдачи в изучении английского! 🚀"
    await m.answer(t,reply_markup=K.m())

@dp.callback_query(F.data=="l101")
async def p_l_s(c:CallbackQuery,s:FSMContext):
    await c.message.answer(" Введите ваш логин:")
    await s.set_state(S100.w101)
    await c.answer()

@dp.message(S100.w101)
async def p_l_i(m:Message,s:FSMContext):
    if len(m.text)<3:
        await m.answer(" Логин должен содержать минимум 3 символа. Попробуйте еще раз:")
        return
    await s.update_data(l101=m.text.strip())
    await m.answer("🔒 Введите ваш пароль:")
    await s.set_state(S100.w102)

@dp.message(S100.w102)
async def p_p_i(m:Message,s:FSMContext):
    d=await s.get_data()
    l=d['l101']
    p=sha256(m.text.encode()).hexdigest()
    r=await d100.f1("SELECT u101,r101 FROM a100 WHERE l101=? AND p101=?",(l,p))
    if r:
        u,ro=r
        await u100.u(u)
        t=f" Вы успешно авторизованы как{'преподаватель'if ro=='teacher'else'ученик'}!"
        await m.answer(t,reply_markup=K.m(ro))
    else:
        await m.answer(" Неверный логин или пароль. Попробуйте еще раз или зарегистрируйтесь.",reply_markup=K.a())
    await s.clear()

@dp.callback_query(F.data=="r101")
async def p_r_s(c:CallbackQuery,s:FSMContext):
    await c.message.answer(" Введите желаемый логин(минимум 3 символа):")
    await s.set_state(S100.w101)
    await c.answer()

@dp.callback_query(F.data.startswith("r"))
async def p_r_s(c:CallbackQuery,s:FSMContext):
    ro=c.data[1:]
    d=await s.get_data()
    s=await u100.c(u=c.from_user.id,n=c.from_user.username or"",l=d['l101'],p=sha256(d['p101'].encode()).hexdigest(),r=ro)
    if s:
        t=f" Регистрация завершена! Вы зарегистрированы как{'преподаватель'if ro=='teacher'else'ученик'}."
        await c.message.answer(t,reply_markup=K.m(ro))
    else:
        await c.message.answer(" Ошибка регистрации. Возможно, пользователь с таким логином уже существует.",reply_markup=K.a())
    await s.clear()

@dp.callback_query(F.data=="t201")
async def p_t_s(c:CallbackQuery,s:FSMContext):
    us=await u100.g(c.from_user.id)
    if not us:
        await c.answer(" Сначала необходимо авторизоваться!")
        return
    l=us['l201']
    w=w100.r(l)
    i=i100.g(w,l)
    await s.update_data(w101=w,l201=l)
    await s.set_state(S200.w201)
    t=f"📝 Уровень: <b>{C.L[l]['n']}</b>\nПереведите это слово на русский:"
    await c.message.answer_photo(photo=i,caption=t,reply_markup=K.t())
    await c.answer()

@dp.message(S200.w201)
async def p_t(m:Message,s:FSMContext):
    u=m.from_user.id
    a=m.text.strip()
    d=await s.get_data()
    w=d['w101']
    l=d['l201']
    c=w100.v(w,a)
    t=w100.g(w)
    conf=C.L.get(l,{})
    s=10*conf.get('m',1)if c else 0
    wd=1 if c else 0
    await u100.a(u,w,c)
    await u100.u(u,s,wd)
    if c:
        r=f" <b>Правильно!</b>\n+{s} очков\n💡 Слово '<i>{w}</i>' переводится как '<i>{t}</i>'"
    else:
        r=f" <b>Неверно</b>\n💡 Правильный перевод: '<i>{t}</i>'\n📝 Ваш ответ: '{a}'"
    await m.answer(r,reply_markup=K.r())
    await s.clear()

@dp.callback_query(F.data=="s203")
async def p_s_w(c:CallbackQuery,s:FSMContext):
    await s.clear()
    await p_t_s(c,s)

@dp.callback_query(F.data=="r201")
async def p_r_w(c:CallbackQuery,s:FSMContext):
    u=c.from_user.id
    r=await d100.f1("SELECT w101 FROM w100 WHERE u101=? ORDER BY d201 DESC LIMIT 1",(u,))
    if r:
        w=r[0]
        us=await u100.g(u)
        l=us['l201']if us else 1
        await s.update_data(w101=w,l201=l)
        await s.set_state(S200.w201)
        i=i100.g(w,l)
        t=f"<b>Попробуйте еще раз</b>\nУровень: <b>{C.L[l]['n']}</b>\nПереведите это слово на русский:"
        await c.message.answer_photo(photo=i,caption=t,reply_markup=K.t())
    await c.answer()

@dp.callback_query(F.data=="n201")
async def p_n_w(c:CallbackQuery,s:FSMContext):
    await p_t_s(c,s)

@dp.callback_query(F.data=="s201")
@dp.message(Command("stats"))
async def p_s(c:CallbackQuery|Message):
    if isinstance(c,CallbackQuery):
        m=c.message
        u=c.from_user.id
        await c.answer()
    else:
        m=c
        u=m.from_user.id
    us=await u100.g(u)
    if not us:
        await m.answer("Статистика недоступна. Сначала необходимо авторизоваться!",reply_markup=K.a())
        return
    r=await d100.f1("SELECT COUNT(*),SUM(CASE WHEN c201=1 THEN 1 ELSE 0 END),COUNT(DISTINCT w101)FROM w100 WHERE u101=?",(u,))
    ta,ca,uw=r or(0,0,0)
    ac=(ca/ta*100)if ta>0 else 0
    conf=C.L.get(us['l201'],{})
    n=conf.get('w',0)-us['w201']
    t=f"📊 <b>Ваша статистика</b>\n\n👤 <b>Пользователь:</b> {us['u102'] or'Не указан'}\n<b>Уровень:</b> {conf.get('n','Неизвестно')}(уровень{us['l201']})\n🏆 <b>Очки:</b> {us['s201']}\n\n📈 <b>Прогресс:</b>\n• Изучено слов: {us['w201']}\n• Уникальных слов: {uw}\n• До след. уровня: {max(0,n)} слов\n\n<b>Эффективность:</b>\n• Всего попыток: {ta}\n• Правильных ответов: {ca}\n• Точность: <b>{ac:.1f}%</b>\n\n📅 <b>Регистрация:</b> {us['r201'][:10]}"
    await m.answer(t,reply_markup=K.m(us.get('r101','student')))

@dp.callback_query(F.data=="w301")
async def p_a_w_s(c:CallbackQuery,s:FSMContext):
    us=await u100.g(c.from_user.id)
    if not us or us.get('r101')!='teacher':
        await c.answer("Эта функция доступна только преподавателям!")
        return
    await c.message.answer("<b>Добавление нового слова</b>\n\nВведите английское слово:")
    await s.set_state(S300.w301)
    await c.answer()

@dp.message(S300.w301)
async def p_e_w_i(m:Message,s:FSMContext):
    w=m.text.strip().lower()
    if not w.isalpha():
        await m.answer(" Слово должно содержать только буквы. Попробуйте еще раз:")
        return
    if w in w100.t:
        await m.answer(" Это слово уже есть в словаре. Введите другое слово:")
        return
    await s.update_data(w301=w)
    await m.answer("Теперь введите перевод на русский язык:")
    await s.set_state(S300.w302)

@dp.message(S300.w302)
async def p_r_t_i(m:Message,s:FSMContext):
    t=m.text.strip().lower()
    d=await s.get_data()
    w=d['w301']
    s=w100.a(w,t)
    if s:
        await m.answer(f" Слово успешно добавлено!\n\n<b>{w}</b> - <i>{t}</i>\n\nТеперь оно доступно для изучения всеми учениками.",reply_markup=K.m('teacher'))
    else:
        await m.answer(" Не удалось добавить слово. Попробуйте еще раз.",reply_markup=K.m('teacher'))
    await s.clear()

@dp.callback_query(F.data=="s202")
async def p_s_s(c:CallbackQuery):
    us=await u100.g(c.from_user.id)
    if not us or us.get('r101')!='teacher':
        await c.answer(" Эта функция доступна только преподавателям!")
        return
    s=await d100.fA("""
        SELECT u.u101,u.u102,u.s201,u.l201,u.w201,u.r201,COUNT(w.i),SUM(CASE WHEN w.c201=1 THEN 1 ELSE 0 END)
        FROM u100 u
        LEFT JOIN a100 a ON u.u101=a.u101
        LEFT JOIN w100 w ON u.u101=w.u101
        WHERE a.r101='student'
        GROUP BY u.u101
        ORDER BY u.s201 DESC
        LIMIT 20""")
    if not s:
        await c.message.answer("📊 <b>Статистика учеников</b>\n\nПока нет зарегистрированных учеников.",reply_markup=K.m('teacher'))
        return
    t="📊 <b>Статистика учеников</b>(Топ-20)\n\n"
    for i,st in enumerate(s,1):
        u,n,sc,l,wl,rd,ta,ca=st
        ac=(ca/ta*100)if ta>0 else 0
        t+=f"{i}. <b>{n or'Без имени'}</b>\n   🏆 Очки: {sc}|📈 Уровень: {l}\n   📚 Слов: {wl}|Точность: {ac:.1f}%\n   📅 Регистрация: {rd[:10]}\n\n"
    await c.message.answer(t,reply_markup=K.m('teacher'))
    await c.answer()

@dp.callback_query(F.data=="b101")
async def p_b_m(c:CallbackQuery,s:FSMContext):
    await s.clear()
    us=await u100.g(c.from_user.id)
    r=us.get('r101','student')if us else'student'
    await c.message.answer("🏠 <b>Главное меню</b>",reply_markup=K.m(r))
    await c.answer()

@dp.callback_query(F.data=="h101")
async def p_h(c:CallbackQuery):
    await c_h(c.message,None)
    await c.answer()

@dp.message()
async def p_u_m(m:Message):
    await m.answer("❓ Неизвестная команда. Используйте /start для начала работы или /help для справки.",reply_markup=K.a())

async def main():
    l.info("Starting English Trainer Bot...")
    l.info(f"Database file:{C.D}")
    l.info(f"Available English words:{len(w100.w)}")
    try:await d.start_polling(b)
    except Exception as e:
        l.error(f"Bot stopped with error:{e}")
    finally:
        await b.session.close()
        l.info("Bot stopped")

if __name__=="__main__":asyncio.run(main())
