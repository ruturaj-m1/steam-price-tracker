from functools import wraps
from time import sleep

from utils.logger import Logger

logger = Logger.get_logger()

def retry(
    retries=3,
    delay=2,
    exceptions=(Exception,)
):

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, retries + 1):

                try:

                    logger.info(
                        f"{func.__name__} Attempt {attempt}"
                    )

                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    logger.warning(
                        f"Attempt {attempt} Failed: {e}"
                    )

                    if attempt < retries:
                        sleep(delay)
            raise last_exception
        return wrapper
    return decorator