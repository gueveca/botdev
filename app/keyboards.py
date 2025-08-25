from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton, 
                           InlineKeyboardMarkup, 
                           InlineKeyboardButton,
                           WebAppInfo)
from aiogram.utils.keyboard import InlineKeyboardBuilder,ReplyKeyboardBuilder



keyboard_main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text = "Отправить контакт", request_contact=True)],
    [KeyboardButton(text = "Отправить пользователя")],
    [KeyboardButton(text = "Отправить локацию", request_location=True)]
    ], 
    resize_keyboard=True, 
    input_field_placeholder="Выберите пункт ниже"
)


 # в инлайн клавиатуру всегда обязательно нужно что то одно передать, будь ли это ссылка или данные и проч проч 
keyboard_inline_main = InlineKeyboardMarkup(inline_keyboard=[
    # callback это специальный механизм с помощью которого можно обрабатывать ответы пользователя
    # при помощи нажатия на inline кнопку
    # когда пользователь нажмет на кнопку бот получит объект(callback query) в котором лежит callback_data
    [InlineKeyboardButton(text = "Каталог", callback_data='catalog'),
    InlineKeyboardButton(text = "Корзина", callback_data = "cart")],
    [InlineKeyboardButton(text = "Контакты", callback_data= "contacts")],
    [InlineKeyboardButton(text = "Спонсор", web_app= WebAppInfo(url="https://www.youtube.com/@motleg4177"))]
])


keyboard_cart = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Очистить корзину", callback_data="clear_cart"), 
     InlineKeyboardButton(text="Порыться в корзине", callback_data="rummage_cart")],
    [InlineKeyboardButton(text= "Назад", callback_data="back")]])


keyboard_contacts = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Автор", callback_data="contact_author"), 
     InlineKeyboardButton(text="Продавец", callback_data="contact_salesman")],
    [InlineKeyboardButton(text= "Назад", callback_data="back")]])


keyboard_categories = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Кроссовки👟", callback_data="item_sneakers"), InlineKeyboardButton(text="Шапки💂", callback_data="item_hats")],
    [InlineKeyboardButton(text="Куртки🐓", callback_data="item_jackets"), InlineKeyboardButton(text="Плащи🧥", callback_data="item_raincoats")],
    [InlineKeyboardButton(text="Футболки👕", callback_data="item_tshirts"), InlineKeyboardButton(text="Джинсы👖", callback_data="item_jeans")],
    [InlineKeyboardButton(text="Свитера🧶", callback_data="item_sweaters"), InlineKeyboardButton(text="Рубашки👔", callback_data="item_shirts")],
    [InlineKeyboardButton(text="Шорты🩳", callback_data="item_shorts"), InlineKeyboardButton(text="Платья👗", callback_data="item_dresses")],
    [InlineKeyboardButton(text="Костюмы🕴️", callback_data="item_suits"), InlineKeyboardButton(text="Юбки👗", callback_data="item_skirts")],
    [InlineKeyboardButton(text="Брюки🩳", callback_data="item_pants"), InlineKeyboardButton(text="Носки🧦", callback_data="item_socks")],
    [InlineKeyboardButton(text="Туфли👠", callback_data="item_heels"), InlineKeyboardButton(text="Ботинки👢", callback_data="item_boots")],
    [InlineKeyboardButton(text="Сандали🩴", callback_data="item_sandals"), InlineKeyboardButton(text="Сланцы👡", callback_data="item_flipflops")],
    [InlineKeyboardButton(text="Кеды👟", callback_data="item_canvas"), InlineKeyboardButton(text="Лоферы👞", callback_data="item_loafers")],
    [InlineKeyboardButton(text="Рюкзаки🎒", callback_data="item_backpacks"), InlineKeyboardButton(text="Сумки👜", callback_data="item_bags")],
    [InlineKeyboardButton(text="Очки🕶️", callback_data="item_glasses"), InlineKeyboardButton(text="Часы⌚", callback_data="item_watches")],
    [InlineKeyboardButton(text="Кепки🧢", callback_data="item_caps"), InlineKeyboardButton(text="Платки🧣", callback_data="item_scarves")],
    [InlineKeyboardButton(text="Перчатки🧤", callback_data="item_gloves"), InlineKeyboardButton(text="Шарфы🧣", callback_data="item_scarves2")],
    [InlineKeyboardButton(text="Бейсболки⚾", callback_data="item_baseballcaps"), InlineKeyboardButton(text="Банданы🎭", callback_data="item_bandanas")],
    [InlineKeyboardButton(text="Пуховики🧥", callback_data="item_downjackets"), InlineKeyboardButton(text="Ветровки💨", callback_data="item_windbreakers")]
])


keyboard_back = InlineKeyboardMarkup(inline_keyboard=[ # мы можем много раз возвращать один и тот же callback
    [InlineKeyboardButton(text= "Назад", callback_data="back")] # например чтобы вернуться назад в меню 
]) # то есть вернуть callback другой клавиатуры"""


# функция для работы с KeyboardBilder
async def categories_builder():
    categories_list =[
    'Кроссовки', 'Шапки', 'Куртки', 'Плащи',
    'Футболки', 'Джинсы', 'Свитера', 'Рубашки',
    'Чешки👟'
    ]
    keyboard=InlineKeyboardBuilder()
    for category in categories_list:
        keyboard.add(InlineKeyboardButton(text=category, callback_data=f"item_{category}"))
    keyboard.add(InlineKeyboardButton(text="Назад", callback_data= "back"))
    # возвращаем как маркап так как тг принимает только маркап, аджаст это количество кнопок в одном ряду
    return keyboard.adjust(3).as_markup()  


async def categories_builder_reply():
    categories_list =[
    'Кроссовки👟', 'Шапки', 'Куртки', 'Плащи',
    'Футболки', 'Джинсы', 'Свитера', 'Рубашки'
    ]
    keyboard_reply=ReplyKeyboardBuilder()
    for category in categories_list:
        keyboard_reply.add(KeyboardButton(text=category))
    keyboard_reply.add(KeyboardButton(text="Назад"))
    # возвращаем как маркап так как тг принимает только маркап, аджаст это количество кнопок в одном ряду
    return keyboard_reply.adjust(3).as_markup()  



quiz_keyboard_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Да", callback_data="quiz1_yes"), 
     InlineKeyboardButton(text="Нет", callback_data="quiz1_no")],
    [InlineKeyboardButton(text= "Затрудняюсь ответить", callback_data="quiz1_difficult")]])


quiz_keyboard_2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Да!", callback_data="quiz2_yes"), 
     InlineKeyboardButton(text="Нет...", callback_data="quiz2_no")],
    [InlineKeyboardButton(text= "Человек паук?...", callback_data="quiz2_spider")]])


quiz_keyboard_3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Now", callback_data="quiz3_Now"), 
     InlineKeyboardButton(text="Then", callback_data="quiz3_Then")],
    [InlineKeyboardButton(text= "Never", callback_data="quiz3_Never"),
     InlineKeyboardButton(text= "Please", callback_data="quiz3_Please")]])


quiz_keyboard_4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="4", callback_data="quiz4_4"), InlineKeyboardButton(text="5", callback_data="quiz4_5")]])


quiz_keyboard_5 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Я человек!", callback_data="quiz5_")]]) 
    
quiz_keyboard_6 =   InlineKeyboardMarkup(inline_keyboard=[  
    [InlineKeyboardButton(text="Пройти заново", callback_data="quiz1_")]])


keyboard_youtube = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Открыть Ютуб', web_app=WebAppInfo(url='https://youtube.com'))]
])