import pytest


@pytest.fixture()
def app():
    print("I will be executing first")
    yield
    print("I will be executing last")

def test_app(app):
    print("i will execute after fixtures")