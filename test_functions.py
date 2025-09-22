import pytest

def test_soma():
    assert soma(2, 3) == 5
    assert soma(-1, 1) == 0

def test_divisao():
    assert divisao(10, 2) == 5
    assert divisao(8, 4) == 2
    with pytest.raises(ValueError):
        divisao(10, 0)

def test_soma_fail():
    assert soma(3, 4) == 8