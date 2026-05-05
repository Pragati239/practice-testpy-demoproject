import pytest

@pytest.fixture
def setup():
    print('\n setup method')
    yield 'chrome'
    print('\n close')

@pytest.fixture
def apply():
    yield 
     