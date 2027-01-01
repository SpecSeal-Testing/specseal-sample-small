import pytest

from bill import split, tip, total


@pytest.mark.parametrize("subtotal, percent, expected", [(10000, 20, 2000), (0, 20, 0), (10000, 0, 0), (10000, 50, 5000), (250, 5, 13), (248, 5, 12), (10, 5, 1), (9, 5, 0)])
def test_tip(subtotal, percent, expected):
    assert tip(subtotal, percent) == expected


def test_total():
    assert total(10000, 20) == 12000


@pytest.mark.parametrize("amount, guests, shares", [(900, 3, [300, 300, 300]), (1000, 3, [334, 333, 333]), (1001, 3, [334, 334, 333]), (0, 2, [0, 0]), (500, 1, [500])])
def test_split(amount, guests, shares):
    assert split(amount, guests) == shares


def test_split_allows_twenty_guests():
    assert split(2000, 20) == [100] * 20


def test_a_whole_bill():
    shares = split(total(8450, 18), 4)
    assert shares == [2493, 2493, 2493, 2492]
    assert sum(shares) == 9971


@pytest.mark.parametrize("call, message", [
    (lambda: tip(-1, 10), "subtotal must be 0 or more"),
    (lambda: tip(100, -1), "percent must be from 0 to 50"),
    (lambda: tip(100, 51), "percent must be from 0 to 50"),
    (lambda: tip(10.5, 10), "subtotal must be a whole number"),
    (lambda: tip(True, 10), "subtotal must be a whole number"),
    (lambda: total(100, 51), "percent must be from 0 to 50"),
    (lambda: split(-1, 2), "amount must be 0 or more"),
    (lambda: split(100, 0), "guests must be from 1 to 20"),
    (lambda: split(100, 21), "guests must be from 1 to 20"),
])
def test_bad_input(call, message):
    with pytest.raises(ValueError, match=message):
        call()
