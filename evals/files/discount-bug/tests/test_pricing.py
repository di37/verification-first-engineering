from pricing import subtotal, apply_discount


def test_subtotal():
    assert subtotal([(10, 2), (5, 1)]) == 25


def test_unknown_code_unchanged():
    assert apply_discount(20, "BOGUS") == 20
