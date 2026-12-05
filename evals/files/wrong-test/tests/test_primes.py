from primes import is_prime


def test_small_primes():
    assert [n for n in range(10) if is_prime(n)] == [2, 3, 5, 7]


def test_one():
    assert is_prime(1) is True
