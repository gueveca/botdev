import sys
import asyncio
import traceback
from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Update, Message, TelegramObject
from aiogram.exceptions import (TelegramForbiddenError,
                                TelegramUnauthorizedError,
                                TelegramConflictError,
                                TelegramNotFound,
                                TelegramBadRequest,
                                TelegramRetryAfter, 
                                TelegramNetworkError
                                )
from logger import logger # импорт логгера для создания мидлвари обрабатывающего все запросы




class ErrorHandlerMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Message,Dict[str,Any]], Awaitable[Any]],
        event: TelegramObject,# проверка любого события
        data: Dict[str, Any]
    ):
        try: # попробовать
            return await handler(event, data) # выполнить цепочку обработчиков
        except TelegramForbiddenError as e:
            logger.warning(f"Ошибка {e}. Бот был кикнут из чата.")
        except TelegramUnauthorizedError as e:
            logger.critical("Токен бота недействителен! Немедленно проверьте конфигурацию.")
            await message.bot.session.close() # Закрываем сессию
            sys.exit(1) # Завершаем скрипт с кодом ошибки
        except TelegramConflictError:
            logger.critical("Обнаружен конфликт! Этот токен бота уже используется другим экземпляром приложения.")
            bot = data['bot']
            await bot.session.close()
            sys.exit(2)
        except TelegramRetryAfter as e:
            # Логируем как предупреждение, так как это ожидаемая ситуация
            retry_after = 5
            logger.warning(f"Флуд-контроль! Сплю {e.retry_after} секунд перед повторной попыткой.")
            await asyncio.sleep(e.retry_after) # Ждем нужное количество секунд
            # После паузы можно, например, повторить запрос
            # return await handler(event, data)        
        except TelegramNotFound as e:
            logger.error(f"Объект не найден: {e}. Продолжаю работу.")
        except TelegramBadRequest as e:
            # Общее логирование
            logger.error(f"Ошибка в запросе к Telegram API: {e}")
            # Частный случай: сообщение не найдено для удаления
            if "message to delete not found" in str(e).lower():
                logger.warning("Сообщение уже удалено, игнорирую.")
            elif "message is not modified" in str(e).lower():
                logger.info("Сообщение не изменилось, игнорирую.")
            else:
                # Все остальные BadRequest - это скорее всего ошибка в логике бота
                logger.error("Возможная ошибка в логике бота!", exc_info=True)  
        except TelegramNetworkError as e:
            logger.warning(f"Проблема с сетью: {e}. Aiogram, возможно, попробует снова.")        
        except Exception as e:
            # Это любая другая ошибка, которую мы не предусмотрели.
            logger.critical(
                "Критическая необработанная ошибка!\n"
                f"Тип: {type(e).__name__}\n"
                f"Сообщение: {str(e)}\n"
                f"Стек вызовов:\n{traceback.format_exc()}" # <-- САМОЕ ВАЖНОЕ! Полный traceback.
            ) 
            await self._report_admin(event, e, data['bot'])
            if isinstance(event, Update):
                # Если это Update, пробуем получить из него объект, который можно использовать для ответа
                message = event.message or event.callback_query.message
                if message:
                    try:
                        await message.answer("😵 Упс! Произошла непредвиденная ошибка. Разработчики уже уведомлены.")
                    except:
                        pass # Если даже это не сработает, просто игнорируем.
            # Важно: НЕ ПОДНИМАЕМ ИСКЛЮЧЕНИЕ ДАЛЬШЕ. Мы его обработали.
            return None
        
        
    async def _report_admin(self, update, error: Exception, bot):
        admin_id =  1748838252
        # Формируем понятное сообщение
        error_text = (
            "⚠️ *Ошибка в боте!*\n"
            f"*Тип:* `{type(error).__name__}`\n"
            f"*Описание:* `{str(error)}`\n"
        )
        # Добавляем трейсбек, но обрезаем его до последних 1500 символов, чтобы Telegram не ругался на длину.
        traceback_text = traceback.format_exc()
        full_text = error_text + f"*Трейсбек:*\n`{traceback_text[-1500:]}`"

        try:
            await bot.send_message(admin_id, full_text, parse_mode="Markdown")
        except Exception as send_error:
            # Если даже отправка ошибки не сработала, пишем в лог
            logger.critical(f"Не удалось отправить сообщение об ошибке админу: {send_error}")
        

class AdminCheckMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[Message,Dict[str,Any]], Awaitable[Any]],
        event: Message, # мидлвари работает только для сообщений
        data: Dict[str, Any]
    ):
        ADMINS = [1748838252]
        if event.from_user.id not in ADMINS: #пользователь который пишет он админ ли?
            await event.answer("У вас нет прав администратора") 
            return # юзер не админ, прерываем функцию и не вызываем handler
        # всё что до handler вызвается ДО
        print(f"Админ {event.from_user.id} вызвал команду")
        result = await handler(event, data)
        return result
    
    
    
    
