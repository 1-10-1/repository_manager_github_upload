import typing
from time import time, gmtime, strftime

from colorama import Fore

from src.no_sep_print import nosep_print

class Stopwatch:
    def __init__(self):
        self.operation: typing.Optional[str] = None
        self.start_time: typing.Optional[time] = None

    def start(self, operation):
        self.operation = operation
        self.start_time = time()

    def finish(self):
        nosep_print(
            Fore.BLUE,
            '{0} took {1} to finish.'.format(
                self.operation, strftime(
                    '%H hours, %M minutes and %S second(s)',
                    gmtime(time() - self.start_time),
                ),
            )
        )
