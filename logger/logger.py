import logging
import builtins
import os
import sys
from datetime import datetime
from typing import TextIO, Optional, Callable
from functools import wraps
from pathlib import Path
from enum import Enum

class LogLevel(Enum):
    CRITICAL = 50
    FATAL = CRITICAL
    ERROR = 40
    WARNING = 30
    WARN = WARNING
    INFO = 20
    DEBUG = 10
    NOTSET = 0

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
        log_args: bool = False,
        log_result: bool = False,
        func: Optional[Callable] = None,
    ) -> Callable:
        """Декоратор для логирования вызовов функций

        Args:
            log_args (bool, optional): Логировать ли вызов. Defaults to False.
            log_result (bool, optional): Логировать ли возвращаемый результат. Defaults to False.
        """
        if func is None:
            return lambda f: self.log_function(log_args, log_result,f)

        def wrapper(*args, **kwargs):
            if log_args:
                args_repr = ", ".join(map(repr,args))
                kwargs_repr = ", ".join(map(lambda k,v:f"{k}={v!r}",kwargs))
                if len(kwargs_repr)==0:
                    signature = args_repr
                elif len(args_repr)==0:
                    signature = kwargs_repr
                else:
                    signature = f"{args_repr}, {kwargs_repr}"
                self._logger.info(
                    f"Calling {func.__name__}({signature})"
                )
            try:

                result = func(*args, **kwargs)
                if log_result:
                    self._logger.info(
                        f"Function '{func.__name__}' returned: {repr(result)}"
                    )

                return result
            except Exception as e:
                self._logger.error(f"Error in {func.__name__}: {str(e)}", exc_info=True)
                raise

        return wrapper

    def log_message(self, message: str, level: LogLevel = LogLevel.INFO):
        """Логирование произвольного сообщения"""
        if level.value>=LogLevel.CRITICAL.value:
            self._logger.critical(message)
            return
        [self._logger.debug,self._logger.info,
         self._logger.warning,self._logger.error][level.value//10-1](message)

    def set_level(self,level: LogLevel):
        self._logger.setLevel(level.value)
    @property
    def log_file(self):
        return self._log_file


if __name__ == "__main__":
    l = Logger()
    l2 = Logger()
    l2.set_level(LogLevel.DEBUG)
    l.log_message(l is l2,LogLevel.CRITICAL)

    @l.log_function()
    def add(a,b):
        return a+b
    
    add(4,6)
    add("hi"," abc")
    add(4,"abc")
