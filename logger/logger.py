import logging
import builtins
import os
import sys
from datetime import datetime
from typing import TextIO, Optional, Callable
from functools import wraps
from pathlib import Path


class Logger:
    _instance: Optional["Logger"] = None

    def __new__(cls, log_dir: str = None):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

            if log_dir is None:
                log_dir = os.path.join(Path(__file__).parent.parent, "logs")

            os.makedirs(log_dir, exist_ok=True)

            log_file = os.path.join(
                log_dir, f"{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"
            )

            cls._instance._logger = logging.getLogger(__name__)
            cls._instance._logger.setLevel(logging.DEBUG)

            file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
            file_handler.setFormatter(
                logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
            )

            cls._instance._logger.addHandler(file_handler)

            cls._instance._log_file = log_file

        return cls._instance

    def __init__(self):
        self._logger: logging.Logger

    def override_output(self):
        """Подменяем стандартные методы вывода"""
        self._original_print = builtins.print
        self._original_stdout = sys.stdout
        self._original_stderr = sys.stderr

        def custom_print(*args, **kwargs):
            message = " ".join(str(arg) for arg in args)
            self._logger.info(message)
            self._original_print(*args, **kwargs)

        builtins.print = custom_print

        class StreamToLogger(TextIO):
            def __init__(self, logger, original_stream):
                self.logger = logger
                self.original_stream = original_stream
                self.mybuffer = []

            def write(self, message):
                if not message.strip() or message == "\n":
                    return
                self.original_stream.write(message)

            def flush(self):
                self.original_stream.flush()

            def isatty(self):
                return False

        sys.stdout = StreamToLogger(self._logger, self._original_stdout)
        sys.stderr = StreamToLogger(self._logger, self._original_stderr)

    def log_function(
        self,
        func: Optional[Callable] = None,
        *,
        log_args: bool = False,
        log_result: bool = False,
    ) -> Callable:
        """Декоратор для логирования вызовов функций

        Args:
            func (Optional[Callable], optional): Функция. Defaults to None.
            log_args (bool, optional): Логировать ли вызов. Defaults to False.
            log_result (bool, optional): Логировать ли возвращаемый результат. Defaults to False.
        """
        if func is None:
            return lambda f: self.log_function(
                f, log_args=log_args, log_result=log_result
            )

        @wraps(func)
        def wrapper(*args, **kwargs):
            if log_args:
                args_repr = [repr(a) for a in args]
                kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
                signature = ", ".join(args_repr + kwargs_repr)
                self._logger.info(
                    f"Calling {func.__name__}({log_unknown_objects(signature)})"
                )
            try:

                result = func(*args, **kwargs)

                if log_result:
                    self._logger.info(
                        f"Function '{func.__name__}' returned: {log_unknown_objects(result)}"
                    )
                else:
                    self._logger.info(
                        f"Function '{func.__name__}' completed successfully"
                    )

                return result
            except Exception as e:
                self._logger.error(f"Error in {func.__name__}: {str(e)}", exc_info=True)
                raise

        return wrapper

    def log_error(
        self, func: Optional[Callable] = None, *, log_args: bool = False
    ) -> Callable:
        """Декоратор для логирования только ошибок

        Args:
            func (Optional[Callable], optional): Функция. Defaults to None.
            log_args (bool, optional): Логировать ли вызов, если будет ошибка. Defaults to False.
        """
        if func is None:
            return lambda f: self.log_error(f, log_args=log_args)

        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                if log_args:
                    args_repr = [repr(a) for a in args]
                    kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
                    signature = ", ".join(args_repr + kwargs_repr)
                    self._logger.info(
                        f"Calling {func.__name__}({log_unknown_objects(signature)})"
                    )
                self._logger.error(f"Error in {func.__name__}: {str(e)}", exc_info=True)
                raise

        return wrapper

    def log_message(self, message: str, level: str = "info"):
        """Логирование произвольного сообщения"""
        level = level.lower()
        if level == "debug":
            self._logger.debug(message)
        elif level == "info":
            self._logger.info(message)
        elif level == "warning":
            self._logger.warning(message)
        elif level == "error":
            self._logger.error(message)
        elif level == "critical":
            self._logger.critical(message)
        else:
            self._logger.info(message)

    @property
    def log_file(self):
        return self._log_file


logger = Logger()


def safe_repr(obj) -> str:
    """
    Универсальное представление объекта с обработкой всех типов:
    - Сначала пытается использовать repr()
    - Если возникает исключение, использует str()
    - Если и это не работает, возвращает информацию о типе
    - Обрезает слишком длинные строки
    """
    try:
        # Пробуем repr() сначала
        result = repr(obj)
        return result
    except Exception:
        try:
            result = str(obj)
            return f"[str] {result}"
        except Exception:
            return f"<unrepresentable object of type {type(obj)}>"


def log_unknown_objects(*args):
    """
    Логирует произвольные объекты с безопасным преобразованием в строку
    """
    parts = []
    for obj in args:
        if isinstance(obj, (list, tuple, set, dict)):
            parts.append(process_collection(obj))
        else:
            parts.append(safe_repr(obj))

    return " ".join(parts)


def process_collection(collection) -> str:
    """Обработка вложенных коллекций"""
    if isinstance(collection, dict):
        items = [f"{safe_repr(k)}: {safe_repr(v)}" for k, v in collection.items()]
        return "{" + ", ".join(items) + "}"
    elif isinstance(collection, (list, tuple, set)):
        opener = (
            "["
            if isinstance(collection, list)
            else "(" if isinstance(collection, tuple) else "{"
        )
        closer = (
            "]"
            if isinstance(collection, list)
            else ")" if isinstance(collection, tuple) else "}"
        )
        items = [safe_repr(item) for item in collection]
        return opener + ", ".join(items) + closer
    return safe_repr(collection)
