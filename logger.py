import logging
import sys 
from pathlib import Path


Path("logs").mkdir(exist_ok=True) # создание папки для логов


# Создание и настрйока логгера
logger = logging.getLogger(__name__) # логированеи в текущем файле
logger.setLevel(logging.DEBUG) # минимальный уровень логирования - все запросы, ловит ВСЁ


# создание форматера - оперделяет вид сообщений
console_formater = logging.Formatter( # консольные сообщения попроще
    fmt="%(asctime)s - %(levelname)s - %(message)s", # Время, Уровень, Сообщение
    datefmt="%H:%M:%S" # Формат времени только часы:минуты:секунды
)
file_formater = logging.Formatter( # сообщения для файла - сложнее
    fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s", # Добавилось имя модуля
    datefmt="%Y-%m-%d %H:%M:%S" # Полная дата и время
)


console_handler = logging.StreamHandler(stream=sys.stdout) # stdout это вывод в консоль
console_handler.setLevel(logging.INFO) # в консоль выводить инфо и выше
console_handler.setFormatter(console_formater) # привязываем консольный ввод

# Обработчик для файла
file_handler = logging.FileHandler(filename="logs/bot.log", encoding='utf-8') # Пишем в файл bot.log в папке logs
file_handler.setLevel(logging.DEBUG) # В файл пишем ВСЁ (начиная от DEBUG)
file_handler.setFormatter(file_formater) # Привязываем подробный форматтер

# 4. Добавляем обработчики к нашему логгеру
logger.addHandler(console_handler)
logger.addHandler(file_handler)