import pytest

from utils.retry import retry

counter = 0

@retry(retries=3, delay=0)
def sample():
    global counter
    counter += 1
    raise Exception("Failed")

def test_retry():
    with pytest.raises(Exception):
        sample()
    assert counter == 3