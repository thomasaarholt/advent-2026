from collections.abc import Callable, Generator
from contextlib import contextmanager
from functools import wraps
from time import perf_counter


@contextmanager
def elapsed(label: str) -> Generator[None]:
    start = perf_counter()
    try:
        yield
    finally:
        print(f"    {label}: {(perf_counter() - start) * 1000:.2f} ms")


def timed[**P, R](func: Callable[P, R]) -> Callable[P, R]:
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        name = getattr(func, "__qualname__", "MISSING_NAME")
        with elapsed(name):
            return func(*args, **kwargs)

    return wrapper
