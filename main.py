import os # модуль чтобы достать переменную из окружения
import asyncio # импорт для запуска основной асинхронной функции main
from aiogram import Bot, Dispatcher # 2 класса- бот, диспетчер 
# принято что файлы которые начинаются с точки игнорируется и не выгружаются в облако) нр github
from dotenv import load_dotenv # пакет позволяет считывать секретные переменные окружения из файла .env 
from app.handlers import router, admin
from aiogram.fsm.storage.redis import RedisStorage # импорт аиограма для работы с редис
import redis.asyncio as aioredis # модуль асинхронной версии redis 
from app.middlewares import AdminCheckMiddleware, ErrorHandlerMiddleware

async def main():
    redis = await aioredis.from_url(f'redis://localhost:6379/0')
    load_dotenv()
    bot = Bot(token=os.getenv("TG_TOKEN")) # создание экземпляра класса Bot 
    await bot.delete_webhook(drop_pending_updates=True) # очистка всех запросов перед следующим запуском
    dp = Dispatcher(storage=RedisStorage(redis)) # меняем хранилище на redis
    dp.message.middleware.register(ErrorHandlerMiddleware())
    dp.callback_query.middleware.register(ErrorHandlerMiddleware())
    dp.message.middleware.register(AdminCheckMiddleware()) # регистрация мидлвари
    dp.startup.register(startup) # регистрируем информационные функции
    dp.shutdown.register(shutdown) 
    dp.include_router(admin) # подключаем еще один роутер - админка(он выше тк строже)
    dp.include_router(router) # подключаем роутер к диспетчеру, он в переменной роутер
    # поллинг это метод получения ответов от сервера путем периодических запросов
    await dp.start_polling(bot) # "Диспетчер, всё время обрабатывай/лови запросы от бота!"


async def startup(dispatcher : Dispatcher): # информационная функция сообщающая о запуске
    print("Бот запущен!")
    

async def shutdown(dispatcher : Dispatcher): # информационная функция сообщающая о выключении
    print("Выключение...")    

 
if __name__=="__main__": # позволяет запускаться именно через файл, а не например через импорт
    try:
        asyncio.run(main())  # Запустить асинхронную функцию вне асинхронной функции нельзя.  
                            # Для этого и нужен единственный импорт из asyncio
    except KeyboardInterrupt:
        print("Бот выключен")                    