import test_food_order
from food_order import calculate_total

def test_order1():
    assert calculate_total(10, 2) == 20

def test_order2():
    assert calculate_total(15, 2) == 30

def test_order3():
    assert calculate_total(10, 10) == 100

def test_order4():
    assert calculate_total(5, 2) == 10

def test_invalid_price():
    with test_food_order.raises(ValueError, match="invalid price"):
        calculate_total(-5, 2)

def test_invalid_quantity():
    with test_food_order.raises(ValueError, match="invalid quantity"):
        calculate_total(10, -1)