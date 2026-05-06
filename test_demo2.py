import pytest


@pytest.mark.smoke
def test_card():
    msg='hello world'
    assert msg == 'hello world', 'Testcase Failed text does not match'