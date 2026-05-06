import pytest


def test_program():
    print("test_program")

@pytest.mark.smoke
@pytest.mark.skip(reason="Bug Not Fixed by developer")
def test_card():
    msg='hello world'
    assert msg == 'hello world', 'Testcase Failed text does not match'

