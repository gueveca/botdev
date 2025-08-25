from aiogram.filters import Filter
from aiogram.types import Message

ADMINS = [1748838252]


class AdminProtect(Filter): # Фильтр проверяющий айди пользователя
    def __init__(self):
        self.admins = ADMINS
    async def __call__(self, update: Message): # если айди совпадает то возвращаем True
        return update.from_user.id in self.admins   
    

class MinLenght(Filter): # Фильтр проверяющий длину сообщения
    def __init__(self, min_length: int):
        self.min_length = min_length 
    async def __call__(self, message: Message): # если длина больше положенной то
        return len(message.text) >= self.min_length # возвращаем True  
    

class IsGroup(Filter):
    async def __call__(self, message: Message) -> bool:
        # В Telegram групповые чаты имеют отрицательный ID
        return message.chat.id < 0
    
    
class IsMedia(Filter):
    async def __call__(self, message: Message): # если фото, видео, стикер, документ
        return bool(message.photo or message.video or message.document or message.sticker)      
    