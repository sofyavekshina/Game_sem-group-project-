import logging


class Logger:
    def __init__(self):
        # Настройка логирования
        logging.basicConfig(
            level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
        )
        self.logger = logging.getLogger(__name__)

    def logInfo(self, func, *args, **kwargs):
        try:
            result = func(*args, **kwargs)
            self.logger.info(
                f"Функция '{func.__name__}' выполнена успешно с результатом: {result}"
            )
            return result
        except Exception as e:
            self.logger.error(f"Ошибка при выполнении функции '{func.__name__}': {e}")
            return None


# Пример использования
def example_function(x, y):
    return x / y  # Может вызвать ZeroDivisionError


logger = Logger()

# Попробуем выполнить функцию с нормальными аргументами
logger.logInfo(example_function, 10, 2)

# Попробуем выполнить функцию с аргументами, которые вызовут исключение
logger.logInfo(example_function, 10, 0)
