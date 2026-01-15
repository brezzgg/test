import time
from typing import Callable

def deco(func: Callable):
    def wrapper(a, b):
        start = time.time()
        res = func(a, b)
        end = time.time()
        print(f"Исполнение функции заняло {end - start} секунд")
        return res
    return wrapper

@deco
def sum_two(a, b):
    time.sleep(1.1)
    return a + b

print(sum_two(3, 4))
