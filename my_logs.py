import logging
import os

class Logger:
    def __init__(self, name, log_dir='logs'):
        self.name = name
        self.log_dir = log_dir

        # Создаем директорию для логов, если её нет
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        # Настройка логгера
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)

        # Формат логов
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        # File handler (запись в файл)
        log_file = os.path.join(log_dir, f'{name}.log')
        self.file_handler = logging.FileHandler(log_file, encoding='utf-8')
        self.file_handler.setLevel(logging.DEBUG)
        self.file_handler.setFormatter(formatter)
        self.logger.addHandler(self.file_handler)

        # Console handler (вывод в консоль) - опционально
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.DEBUG)
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)

    def debug(self, msg, *args, **kwargs):
        self.logger.debug(msg, *args, **kwargs)

    def info(self, msg, *args, **kwargs):
        self.logger.info(msg, *args, **kwargs)

    def warning(self, msg, *args, **kwargs):
        self.logger.warning(msg, *args, **kwargs)

    def error(self, msg, *args, **kwargs):
        self.logger.error(msg, *args, **kwargs)

    def critical(self, msg, *args, **kwargs):
        self.logger.critical(msg, *args, **kwargs)

log = Logger("MyApp")