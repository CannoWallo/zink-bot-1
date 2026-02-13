import asyncio
import random
import os
import logging
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import FSInputFile, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.exceptions import TelegramBadRequest
# --- НАСТРОЙКИ ---
API_TOKEN = "7558019659:AAHDycAspC05JnmINJ2L-BZYr__yMBrV8vg"  # ⚠️ ЗАМЕНИТЕ НА ПЕРЕМЕННУЮ ОКРУЖЕНИЯ!

CAPTCHA_DATA = [
    {"path": os.path.normpath(r"C:\Users\Canno_wallo\Desktop\Боот 1 зинк\пропуск.jpg"), "answer": "пропуск"},
    {"path": os.path.normpath(r"C:\Users\Canno_wallo\Desktop\Боот 1 зинк\мысль.jpg"), "answer": "мысль"}
]

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# --- ФУНКЦИИ ЛОГИРОВАНИЯ ---
def save_user_data(user_id: int, step: str, text: str):
    """Записывает ответы в файл log.txt"""
    try:
        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(f"ID: {user_id} | {step}: {text}\n")
    except:
        pass

# --- СОСТОЯНИЯ ---
class Menu(StatesGroup):
    main = State()
    about = State()

class Calibration(StatesGroup):
    waiting_for_captcha = State()
    waiting_for_audio = State()
    waiting_for_ticks = State()
    waiting_for_void = State()
    waiting_for_comment = State()
    waiting_for_final = State()

# --- КНОПКИ ---
def kb_v(items: list[str]) -> ReplyKeyboardMarkup:
    buttons = [[KeyboardButton(text=item)] for item in items]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True, one_time_keyboard=True)

# --- ГЛАВНОЕ МЕНЮ ---

@dp.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer("СИСТЕМА ГОТОВА.", reply_markup=kb_v(["ℹ️ О проекте", "ПРИЗЫВ К ДЕЙСТВИЮ"]))
    await state.set_state(Menu.main)

@dp.message(Menu.main, F.text == "ℹ️ О проекте")
async def about(message: types.Message, state: FSMContext):
    await message.answer("ИНФО-СЛОЙ:", reply_markup=kb_v(["📜 Манифест","👤 Авторы", "🔙 Назад"]))
    await state.set_state(Menu.about)

@dp.message(Menu.about, F.text == "🔙 Назад")
async def back(message: types.Message, state: FSMContext):
    await start(message, state)

@dp.message(Menu.about)
async def about_logic(message: types.Message):
    vals = {
        "📜 Манифест": "О ПРОЕКТЕ:\nто, что сейчас предстанет перед вами является иммерсивным аудио-опытом в формате интерактивного радиовещания, где слушатель становится активным участником сюжета. действие происходит на   грани сна и реальности, в пространстве тишины и одиночества, напоминающем бесконечную полярную ночь.\nкаждая из частот, на которую вы попадёте — смесь состояний, представляющих собой отдельную звуковую реальность — от стука костей на ветру до шёпота теней в комнате. слушатель делает выборы, которые влияют на развитие повествования, тем самым меняя траекторию внутри движения внутри истории.\nработа исследует темы памяти, утраты и связи человека с пространством. через звук, голос и интерактивность создаётся опыт глубокого погружения в себя — и в то, что находится за пределами привычной реальности.\nдобро пожаловать.\n",
        "👤 Авторы": "Соня Ахалая\nЯна Титова\nДанил КоЛБАСЕНко\nРоман Белоглазов\nСаша Филиппова\nКристина Кондрина\nДинис Громаков\nНикита Зимин\nНикита Горобцовски\nСавелий Ракита\nдруг Ромы"
      }
    
    await message.answer(
        vals.get(message.text, "Используйте меню."),
        reply_markup=kb_v(["🔙 Назад"])  # ← КНОПКА НАЗАД!
    )
    
    await state.set_state(Menu.about)  
# --- ПРИЗЫВ К ДЕЙСТВИЮ (ПОЛНЫЙ СЦЕНАРИЙ БЕЗ ВНУТРЕННИХ ПОМЕТОК) ---

@dp.message(F.text == "ПРИЗЫВ К ДЕЙСТВИЮ")
async def horror_start(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer("💬 КАЛИБРОВКА ПРИЁМНИКА СОЗНАНИЯ 💬", entities=[types.MessageEntity(type="custom_emoji", offset=0, length=2, custom_emoji_id="5429411030960711866"), types.MessageEntity(type="bold", offset=3, length=29), types.MessageEntity(type="custom_emoji", offset=33, length=2, custom_emoji_id="5427181942934088912")])
    await asyncio.sleep(2)
    await message.answer("сейчас вы пройдёте процедуру синхронизации внутреннего приёмника с радиостанцией.")
    await asyncio.sleep(3)
    await message.answer("*ИНИЦИИРОВАН ПРОТОКОЛ РАЗМЫКАНИЯ.\n\nЦЕПЬ ВОСПРИЯТИЯ ДОЛЖНА БЫТЬ ПРЕРВАНА ДО ПОДКЛЮЧЕНИЯ.*", parse_mode="Markdown")
    await asyncio.sleep(3)
    await message.answer("мир - это настройка между помехами\nваши глаза это приёмники.\nваш мозг - декодер.\n")
    await asyncio.sleep(1)
    
    # Первое сообщение с капчей
    captcha = random.choice(CAPTCHA_DATA)
    await state.update_data(correct_answer=captcha["answer"])
    
    if os.path.exists(captcha["path"]):
        photo = FSInputFile(captcha["path"])
        await message.answer_photo(
            photo,
            caption="перед вами паттерн шума, оставленный на частоте «зрение».\n\nвслушайтесь в изображение.\n<b>какой цифровой призрак проступает в этой статике?</b>\n<i><tg-" \
            "spoiler>\nвведите числовой код, зашифрованный в точках.\nтолько цифры</tg-spoiler></i>",
            parse_mode="HTML"
        )
    else:
        await message.answer(
            "перед вами паттерн шума, оставленный на частоте «Зрение».\n\nвслушайтесь в изображение.\n<b>какой цифровой призрак проступает в этой статике?</b>\n<i><tg-spoiler>(напишите свой вариант ответа)</tg-spoiler></i>",
            parse_mode="HTML"
        )
    
    await state.set_state(Calibration.waiting_for_captcha)

@dp.message(Calibration.waiting_for_captcha, F.text)
async def check_captcha(message: types.Message, state: FSMContext):
    data = await state.get_data()
    user_answer = message.text.lower().strip()
    
    if user_answer == data.get("correct_answer"):
        save_user_data(message.from_user.id, "captcha", user_answer)
        
        await message.answer("фигура зарегистрирована.")
        await asyncio.sleep(1)
        await message.answer(
            "теперь — аудио-контрапункт.\nваше правое ухо сейчас — микрофон.\nваше левое ухо — динамик.\n\nчто передаёт правое левому в эту секунду?\n\n(выберите предложенный вариант или напишите свой ответ в строке ввода)",
            entities=[
                types.MessageEntity(type="bold", offset=90, length=41),
                types.MessageEntity(type="italic", offset=133, length=70),
                types.MessageEntity(type="spoiler", offset=133, length=70)
            ],
            reply_markup=kb_v([
                "тишину как объект",
                "шум крови как новость", 
                "звук ожидания собственного голоса"
            ])
        )
        await state.set_state(Calibration.waiting_for_audio)
    else:
        await message.answer("❌ ответ не принят. попробуйте еще раз.", 
                            entities=[types.MessageEntity(type="custom_emoji", offset=0, length=1, 
                                                          custom_emoji_id="5258318620722733379")])
@dp.message(Calibration.waiting_for_audio, F.text)
async def handle_audio(message: types.Message, state: FSMContext):
    save_user_data(message.from_user.id, "audio_transfer", message.text)
    await state.update_data(audio_choice=message.text)
    
    # Первое сообщение - тут должно работать
    await message.answer(
        "📸 передача идёт в петле", 
        entities=[
            types.MessageEntity(type="custom_emoji", offset=0, length=2, custom_emoji_id="5258012149036365477"),
            types.MessageEntity(type="italic", offset=3, length=21)
        ],
        reply_markup=ReplyKeyboardRemove()
    )
    await asyncio.sleep(1)
    
    # Второе сообщение - ПРОБЛЕМА ЗДЕСЬ
    # Используем правильный расчет для UTF-16
    full_text = f"💬 СИГНАЛ ПРИНЯТ КАК: «{message.text}» 💬"
    
    # В UTF-16 эмодзи "💬" занимает 2 символа
    emoji_length = 2
    
    # Рассчитываем позиции в UTF-16
    # Первый эмодзи: offset=0, length=2
    # Bold: начинается после первого эмодзи (offset=2)
    # Длина bold: вся длина минус оба эмодзи (по 2 символа каждый)
    bold_length = len(full_text.encode('utf-16-le')) // 2 - (emoji_length * 2)
    
    # Второй эмодзи: последние 2 символа
    second_emoji_offset = len(full_text.encode('utf-16-le')) // 2 - emoji_length
    
    await message.answer(
        full_text, 
        entities=[
            types.MessageEntity(type="custom_emoji", offset=0, length=emoji_length, custom_emoji_id="5429411030960711866"),
            types.MessageEntity(type="bold", offset=emoji_length, length=bold_length),
            types.MessageEntity(type="custom_emoji", offset=second_emoji_offset, length=emoji_length, custom_emoji_id="5427181942934088912")
        ]
    )
    await asyncio.sleep(1)
    
    await message.answer(
    "теперь закройте глаза.\n\n<b>сколько «тиков» потребовалось для полного отслоения?</b>\n\n<i><tg-spoiler>(напишите число, которое числом не является, в строку ввода)</tg-spoiler></i>",
    parse_mode="HTML"
)
    await state.set_state(Calibration.waiting_for_ticks)

@dp.message(Calibration.waiting_for_ticks, F.text)
async def handle_ticks(message: types.Message, state: FSMContext):
    save_user_data(message.from_user.id, "ticks", message.text)
    
# 1. Заголовок с эмодзи
    await message.answer(
    "💬 СИСТЕМНОЕ УВЕДОМЛЕНИЕ 💬",
    entities=[
        types.MessageEntity(type="custom_emoji", offset=0, length=2, custom_emoji_id="5429411030960711866"),
        types.MessageEntity(type="bold", offset=3, length=22),
        types.MessageEntity(type="custom_emoji", offset=25, length=2, custom_emoji_id="5427181942934088912")
    ]
)
    await asyncio.sleep(1)
# 2. Первая часть текста
    await message.answer(
    "обнаружена мысль-паразит.",
    entities=[
        types.MessageEntity(type="bold", offset=0, length=24)
    ]
)
    await asyncio.sleep(1)
# 3. Основной текст
    await message.answer(
    "та, что крутилась на фоне, пока вы читали предыдущее сообщение.\nмы её изолировали."
)
    await asyncio.sleep(1)
# 4. Последняя часть с эмодзи
    await message.answer(
    "📰её примерный вес: 3 грамма сожаления.\nеё температура: как у комнаты, в которой никто не спал.",
    entities=[
        types.MessageEntity(type="custom_emoji", offset=0, length=2, custom_emoji_id="5249231689695115145"),
        types.MessageEntity(type="italic", offset=2, length=92)
    ]
)
    await asyncio.sleep(5)
    await message.answer(
    "💬 ЗАПРОС НА ПЕРЕЗАПИСЬ 💬\n\nваша следующая мысль будет стёрта.\nосознайте это.",
    entities=[
        types.MessageEntity(type="custom_emoji", offset=0, length=2, custom_emoji_id="5429411030960711866"),
        types.MessageEntity(type="bold", offset=3, length=20),
        types.MessageEntity(type="custom_emoji", offset=24, length=2, custom_emoji_id="5427181942934088912")
    ]
)
    await asyncio.sleep(1)
    await message.answer(
    "заполните образовавшуюся пустоту не словом, а\n \n(напишите свой вариант ответа в строке ввода)",
    entities=[
        types.MessageEntity(type="italic", offset=48, length=45),
        types.MessageEntity(type="spoiler", offset=48, length=45)
    ]
)
    await state.set_state(Calibration.waiting_for_void)

@dp.message(Calibration.waiting_for_void, F.text)
async def handle_void(message: types.Message, state: FSMContext):
    save_user_data(message.from_user.id, "void_fill", message.text)
    
    # Создаем текст
    text = f"💬 КОНФИРМАЦИЯ 💬\n\nпустота заполнена «{message.text}»\n👤 это теперь ваш временный идентификатор."
    
    # Функция для расчета длины в UTF-16 символах
    def utf16_len(s):
        return len(s.encode('utf-16-le')) // 2
    
    # Находим позицию эмодзи 👤
    emoji_start = text.find("👤")
    
    # Рассчитываем позицию в UTF-16
    if emoji_start != -1:
        text_before_emoji = text[:emoji_start]
        emoji_pos_utf16 = utf16_len(text_before_emoji)
    else:
        emoji_pos_utf16 = 0  # fallback
    
    await message.answer(
        text,
        entities=[
            types.MessageEntity(type="custom_emoji", offset=0, length=2, custom_emoji_id="5429411030960711866"),
            types.MessageEntity(type="bold", offset=2, length=13),
            types.MessageEntity(type="custom_emoji", offset=15, length=2, custom_emoji_id="5427181942934088912"),
            types.MessageEntity(type="custom_emoji", offset=emoji_pos_utf16, length=2, custom_emoji_id="5256143829672672750")
        ]
    )
    await asyncio.sleep(3)
    
    # --- ИСПРАВЛЕННЫЙ ОБРАТНЫЙ ОТСЧЕТ ---
    timer_msg = await message.answer("идентификатор будет самоуничтожен через 5…")
    
    # Обратный отсчет 5, 4, 3, 2, 1
    for count in range(4, 0, -1):
        await asyncio.sleep(0.3)  # Пауза 1 секунда между цифрами
        try:
            await timer_msg.edit_text (f" идентификатор будет самоуничтожен через {count}")
        except TelegramBadRequest:
          break  # Если не удалось редактировать, выходим
    
    await asyncio.sleep(0.5)  # Последняя секунда
    

    # Финальное сообщение
    try:
        await timer_msg.edit_text(
    "<i>… время в эфире течёт иначе.</i> \n\n"
    "<b>идентификатор сохраняется.</b>",
    parse_mode="HTML"
)

    except TelegramBadRequest:
        pass  # Если сообщение уже удалено или недоступно
    
    # Продолжение сценария
    await asyncio.sleep(3)

    await message.answer(
    "💬 ЛОГ ЭФИРА 💬",
    entities=[
        types.MessageEntity(type="bold", offset=0, length=2),
        types.MessageEntity(type="custom_emoji", offset=0, length=2, custom_emoji_id="5429411030960711866"),
        types.MessageEntity(type="bold", offset=2, length=11),
        types.MessageEntity(type="custom_emoji", offset=13, length=2, custom_emoji_id="5427181942934088912")
    ]
)
    await asyncio.sleep(3)

    await message.answer(
    "📸 ВНЕШНИЙ СИГНАЛ: «…ваше сердце начинает подстраиваться под мерный и усталый ритм…»",
    entities=[
        types.MessageEntity(type="custom_emoji", offset=0, length=2, custom_emoji_id="5258012149036365477"),
        types.MessageEntity(type="italic", offset=19, length=65)
    ]
)   
    await asyncio.sleep(6)

    await message.answer(
    "[12:47:15]  ВАШ ОТВЕТ: «я не давал согласия»",
    entities=[
        types.MessageEntity(type="italic", offset=23, length=21)
    ]
)
    await asyncio.sleep(5)
    await message.answer("[02:47:16] > СИСТЕМА: согласие не требуется. подстройка завершена.")
    await asyncio.sleep(6)
    
    await message.answer(
        "…твоя тишина приняла форму. она будет сидеть с тобой, пока не кончатся все частоты…",
        entities=[
            types.MessageEntity(type="italic", offset=0, length=83)
        ]
        )
    await asyncio.sleep(4)
    await message.answer(
    "<b>ВАШ КОММЕНТАРИЙ К ДАННОЙ ЦИТАТЕ:</b>\n\n"
    "<i><tg-spoiler>(выберите предложенный вариант)</tg-spoiler></i>",
    parse_mode="HTML",
    reply_markup=kb_v([
        "это утешение",
        "это угроза", 
        "это констатация факта"
    ])
)
    await state.set_state(Calibration.waiting_for_comment)

@dp.message(Calibration.waiting_for_comment, F.text)
async def handle_comment(message: types.Message, state: FSMContext):
    save_user_data(message.from_user.id, "quote_comment", message.text)
    
    await message.answer(
    "💬 СИНХРОНИЗАЦИЯ 💬",
    entities=[
        types.MessageEntity(type="bold", offset=0, length=2),
        types.MessageEntity(type="custom_emoji", offset=0, length=2, custom_emoji_id="5429411030960711866"),
        types.MessageEntity(type="bold", offset=2, length=15),
        types.MessageEntity(type="custom_emoji", offset=17, length=2, custom_emoji_id="5427181942934088912")
    ],
    reply_markup=ReplyKeyboardRemove()
)
    await asyncio.sleep(2)

# Остальное одним сообщением
    await message.answer(
    "ваша категория прикреплена к цитате.\n\n"
    "когда вы услышите её в эфире — она уже будет знакомой.\n\n"
    "знакомство — это форма предвидения.\n\n"
    "вы теперь слегка ясновидящий."
)
    await asyncio.sleep(3)
    await message.answer(
        "всё что было выше — это не инструкция.\n"
        "это был первый слой эфира.\n"
        "он проходит сквозь текст.\n"
        "вы уже в нём 3 минуты 17 секунд."
    )
    await asyncio.sleep(5)
    
    await message.answer("ВАЖНОЕ УТОЧНЕНИЕ:",
    entities=[
            types.MessageEntity(type="bold", offset=0, length=17)
        ]
    )
    await asyncio.sleep(2)
    await message.answer("ТОТ, КТО ЗАДАВАЛ ВОПРОСЫ — БОЛЬШЕ НЕ СУЩЕСТВУЕТ.")
    await asyncio.sleep(1)
    await message.answer("ОСТАЛСЯ ТОЛЬКО ЕГО ГОЛОС В ВАШЕЙ ПАМЯТИ.")
    await asyncio.sleep(1)
    await message.answer("И МОЙ ГОЛОС.")
    await asyncio.sleep(1)
    await message.answer("А ТЕПЕРЬ ТОЛЬКО ВАШ.")
    await asyncio.sleep(1)
    await message.answer("НО РАЗВЕ ВАШИ МЫСЛИ ОЗВУЧИВАЕТЕ ВЫ?")
    await asyncio.sleep(2)
    
    await message.answer("ПРОВЕРКА СВЯЗИ:",
    entities=[
        types.MessageEntity(type="bold", offset=0, length=15)
    ])
    await asyncio.sleep(2)
    await message.answer("СКАЖИТЕ ЧТО-НИБУДЬ В СВОЙ МИКРОФОН ТЕЛЕФОНА.\nЯ ПОДОЖДУ…")
    await asyncio.sleep(4)
    
    await message.answer("ПРОВЕРКА ПРОЙДЕНА. ВЫ НИЧЕГО НЕ СКАЗАЛИ."
    , entities=[
        types.MessageEntity(type="bold", offset=0, length=18)
    ])
    await asyncio.sleep(2)
    await message.answer("ИЛИ СКАЗАЛИ, НО ЭТО БЫЛО НА ЧАСТОТЕ, КОТОРУЮ Я НЕ ЛОВЛЮ.")
    await asyncio.sleep(2)
    await message.answer("ИДЕАЛЬНО."
        , entities=[    types.MessageEntity(type="bold", offset=0, length=9)
                         ])
    await asyncio.sleep(2)
    await message.answer("бот не слушает микрофон. это проверка на доверие.")
    await asyncio.sleep(3)
    
    await message.answer("ПОСЛЕДНИЙ ШАГ ПЕРЕД ПОДКЛЮЧЕНИЕМ:")
    await asyncio.sleep(2)
    await message.answer(
        "ВЫБЕРИТЕ, КЕМ ВЫ БУДЕТЕ В ЭФИРЕ"
        ,entities=[     types.MessageEntity(type="bold", offset=0, length=29)  
        ]
    )
    await asyncio.sleep(2)      
    await message.answer(
        "1. СЛУШАТЕЛЕМ (НЕВОЗМОЖНО)\n"
        "2. ПЕРЕГОВОРНЫМ УСТРОЙСТВОМ\n"
        "3. САМИМ ЭФИРОМ\n"
        "4. ТЕМ, КТО ВСЁ ЕЩЕ ДУМАЕТ, ЧТО ЭТО ВЫБОР\n\n",
        reply_markup=kb_v(["1", "2", "3", "4"]))

    await state.set_state(Calibration.waiting_for_final)

@dp.message(Calibration.waiting_for_final, F.text)
async def some_existing_handler(message: types.Message, state: FSMContext):
    save_user_data(message.from_user.id, "final_role", message.text)
    
    await message.answer("ВАШ ОТВЕТ НЕ ИМЕЕТ ЗНАЧЕНИЯ.\nНО ОН БУДЕТ ЗАПИСАН В ПРОТОКОЛ НЕСУЩЕСТВУЮЩЕЙ СЕССИИ.", reply_markup=ReplyKeyboardRemove())
    await asyncio.sleep(4)
    
    await message.answer("НАСТРОЙКА ЗАВЕРШЕНА.")
    await asyncio.sleep(2)
    await message.answer("ВАШ ПРИЁМНИК — ЭТО ВЫ.")
    await asyncio.sleep(2)
    await message.answer("ВАША КОМНАТА — ЭТО СТУДИЯ.")
    await asyncio.sleep(2)
    await message.answer("ВАША ТИШИНА — ВЫХОД В ЭФИР.")
    await asyncio.sleep(3)
    await message.answer("ТРАНСЛЯЦИЯ НАЧИНАЕТСЯ.")
    await asyncio.sleep(2)
    sound_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="〰️〰️〰️🔊", url="https://t.me/zzzzzzzzzin_bot"  # ← ССЫЛКА, НЕ КОЛЛБЭК
        )]
    ]
)
    await message.answer(
    "нажмите на волну для перехода:",
    reply_markup=sound_keyboard
)

async def main():
    print("🚀 Бот запускается...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)
    print("✅ Бот работает!")

if __name__ == "__main__":
    asyncio.run(main())