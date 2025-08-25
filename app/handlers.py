import asyncio
from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove, CallbackQuery # второй класс убирает реплай клавиатуру
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.enums import ChatAction # класс позволяет добавить плашку сверху, например "печатает..."
from aiogram.fsm.context import FSMContext
import app.keyboards as kb
import app.states as st
from app.filters import AdminProtect, MinLenght, IsGroup, IsMedia

router = Router() # создаем объект класса роутер
admin = Router()


"""@router.message(IsMedia())
async def ismedia(message: Message):
    await message.answer("Я не умею обрабатывать фото, документы и так далее(")
    
    
@router.message(Command("admin_menu"))
async def admin_cmd(message : Message):
    await message.answer("Добро пожаловать, хозяин!")


@admin.message(AdminProtect(), Command("apanel"))
async def apanel(message: Message):
    await message.answer("🔐 Админ-панель: секретные настройки")


@router.message(IsGroup(), Command("rules"))
async def show_rules(message: Message):
    await message.answer("Правила группы: 1. Быть крутым")


@router.message(MinLenght(10))
async def long_message(message : Message):
    await message.answer("Слишком длинное сообщение")"""


@router.message(CommandStart(deep_link=True)) # реферальная система с определенным кодом(перед основным start)
async def cmd_start_deeplink(message: Message, command: CommandObject):
    await message.bot.send_chat_action(chat_id=message.from_user.id, #chat_id равен id пользователя
                                       action=ChatAction.TYPING) # печатает...
    # бесплатный лимит для бота - 30 сообщений в секунду, если больше то ошибка 429(слишком много запросов) 
    # для того чтобы вписаться в лимит при большом потоке пользователей можно использовать задержку(sleep)
    await asyncio.sleep(0.2) # задержка отправки на 0.2 секунды + иллюзия печати от бота на 0.2 секунды)   
    if not command.args: # если нет аргумента в команде(лишняя строка)
        await message.answer("⚠️ Реферальная ссылка не содержит кода!")
        return # ничего не возвращаем
    if not command.args.isdigit(): # если не цифра
        await message.answer("❌ Ошибка! Код должен состоять только из цифр")
        return
    ref_code = int(command.args) 
    valid_code = 21331  # Ваш действительный код
    if ref_code == valid_code: # проверка правильности введенного кода
        await message.answer(
            "🎉 Добро пожаловать по реферальной ссылке!\n"
            "✅ Вы получили скидку 20% на первую покупку!\n"
            "Ваш код: 21331", reply_markup=kb.keyboard_inline_main
        )
    else:
        await message.answer(f"⚠️ Неверный реферальный код! Вы ввели: {ref_code}")


@router.message(CommandStart())
async def cmd_start(message : Message): # названия функций не влияет ни на что
    await message.bot.send_chat_action(chat_id=message.from_user.id,
                                       action=ChatAction.TYPING)
    await asyncio.sleep(0.2)
    await message.answer('🌟 Добро пожаловать в интернет магазин "Барахолочка"\n \n'
                         "Введите /start <код> для активации реферальной программы\n"
                         "Или выебите пункт ниже!👇", reply_markup=kb.keyboard_inline_main)
    
    
@router.message(F.document) # cкачивание файла автоматически
async def document_handler(message : Message):
   wait_msg = await message.answer("Скачивание файла")
   document = message.document # передаем в переменную файл
   await message.bot.download(document) 
   await wait_msg.delete()
    
@router.message(F.text== "привет")
async def hello(message : Message):
    await message.bot.send_chat_action(chat_id=message.from_user.id,
                                       action=ChatAction.TYPING)
    await asyncio.sleep(0.2)
    await message.reply(f"Привет, {message.from_user.first_name}")
    await message.answer(f"Ваш ID: {message.from_user.id}", 
                         reply_markup=kb.keyboard_youtube) # чтобы клавиатура не мешала - убираем



@router.message(Command("help"))
async def cmd_help(message : Message): # принимает параметр который является обьектом Message
    await message.bot.send_chat_action(chat_id=message.from_user.id,
                                       action=ChatAction.TYPING)
    await asyncio.sleep(0.2)
    await message.answer("Ахренеть фанфакт выдал")
                         

@router.callback_query(F.data == 'back')
async def catalog(callback: CallbackQuery):
    await callback.answer('Вы ушли назад')
    await callback.message.edit_text('Выберите пункт меню', reply_markup=kb.keyboard_inline_main)


@router.callback_query(F.data == 'catalog')
async def catalog(callback: CallbackQuery):
    await callback.answer('Вы выбрали каталог')  # данные метод - некое уведомление
    # очень красиво изменять сообщение с помощью метода edit_text, нежели отправлять новое
    await callback.message.edit_text('Выберите категорию', reply_markup=await kb.categories_builder()) 


@router.callback_query(F.data == 'cart')
async def catalog(callback: CallbackQuery):
    await callback.answer('Вы живете в корзине')  # данные метод - некое уведомление
    # очень красиво изменять сообщение с помощью метода edit_text, нежели отправлять новое
    await callback.message.answer("Корзина очищена") 
    

@router.callback_query(F.data == "contacts")
async def catalog(callback: CallbackQuery):
    await callback.answer('Важные контакты')  # данные метод - некое уведомление
    # очень красиво изменять сообщение с помощью метода edit_text, нежели отправлять новое
    await callback.message.edit_text('Выебите пункт меню', reply_markup= kb.keyboard_contacts) 


@router.callback_query(F.data == "clear_cart")
async def catalog(callback: CallbackQuery):
    await callback.answer('Вам удалось очистить мусорку', show_alert=True)  # данные метод - некое уведомление
    # очень красиво изменять сообщение с помощью метода edit_text, нежели отправлять новое
    await callback.message.edit_text('Выберите пункт меню', reply_markup= kb.keyboard_back) 
    
@router.callback_query(F.data == "rummage_cart")
async def catalog(callback: CallbackQuery):
    await callback.answer('Вы порылись в мусорке но ничего не нашли(', show_alert=True)  # данные метод - некое уведомление
    # очень красиво изменять сообщение с помощью метода edit_text, нежели отправлять новое
    await callback.message.edit_text('Выберите пункт меню', reply_markup= kb.keyboard_back) 

@router.callback_query(F.data == "contact_author")
async def catalog(callback: CallbackQuery):
    await callback.answer('Номер телефона автора:\n 8-923-112-21-43', show_alert=True)  # данные метод - некое уведомление
    # очень красиво изменять сообщение с помощью метода edit_text, нежели отправлять новое
    await callback.message.edit_text('Выберите пункт меню', reply_markup= kb.keyboard_contacts) 
    
    
@router.callback_query(F.data == "contact_salesman")
async def catalog(callback: CallbackQuery):
    await callback.answer('Номер продавца: \n 8-1488-52-42😂', show_alert=True)  # данные метод - некое уведомление
    await callback.message.edit_text('Выберите пункт меню', reply_markup= kb.keyboard_contacts) 
    
    
# для этого и нужен метод startswith, если очень много callbackов то можно просто ловить все что начинается с...
# вместо прописи каждого обработчика отдельно    
@router.callback_query(F.data.startswith('item_'))
async def categories(callback: CallbackQuery):
    await callback.answer('') # callback всегда нужно использовать с callback.answer
    await callback.message.edit_text(f'Вы выбрали категорию {callback.data}', reply_markup=kb.keyboard_back)
    
    
@router.message(Command("quiz"))
async def cmd_quiz(message : Message, state: FSMContext):
    await state.set_state(st.Register.quiz1)
    await message.answer("Небольшой опрос")
    await message.answer("0/5 вопросов\n"
        "Вы считаете себя умным?", reply_markup=kb.quiz_keyboard_1)
    

@router.callback_query(F.data.startswith('quiz1_'))
async def quiz1(callback: CallbackQuery, state : FSMContext):
    await callback.answer('Прекрасный ответ!')
    await state.update_data(quiz1=callback.data)
    await state.set_state(st.Register.quiz2)
    await callback.message.edit_text("1/5 вопросов\n"
        "Большая сила - это большая ответственность?", reply_markup=kb.quiz_keyboard_2) 
 
    
@router.callback_query(F.data.startswith('quiz2_'))
async def quiz1(callback: CallbackQuery, state : FSMContext):
    await callback.answer('Замечательный ответ!')
    await state.update_data(quiz2=callback.data)
    await state.set_state(st.Register.quiz3)
    await callback.message.edit_text("2/5 вопросов\n"
        "Don't Stop Me ...", reply_markup=kb.quiz_keyboard_3)  
    
    
@router.callback_query(F.data.startswith('quiz3_'))
async def quiz1(callback: CallbackQuery, state : FSMContext):
    await callback.answer('Лучший ответ!')
    await state.update_data(quiz3=callback.data)
    await state.set_state(st.Register.quiz4)
    await callback.message.edit_text("3/5 вопросов\n"
        "2+2 = ?", reply_markup=kb.quiz_keyboard_4)         
    
@router.callback_query(F.data.startswith('quiz4_'))
async def quiz1(callback: CallbackQuery, state : FSMContext):
    await callback.answer('Лучший ответ!')
    await state.update_data(quiz4=callback.data)
    await state.set_state(st.Register.quiz5)
    await callback.message.edit_text("4/5 вопросов\n"
        "Вы человек?", reply_markup=kb.quiz_keyboard_5)  
    
@router.callback_query(F.data.startswith('quiz5_'))
async def quiz1(callback: CallbackQuery, state : FSMContext):
    await callback.answer('Вперед!')
    await state.update_data(quiz5=callback.data)
    await callback.message.edit_text("5/5 вопросов\n"
        "Опрос успешно пройден!",reply_markup=kb.quiz_keyboard_6)
    await state.clear()   
    
    
