import pytest
from recursion import factorial, fib, fib_fast, to_binary, hanoi

# 3 теста
@pytest.mark.parametrize("n, expected", [(0, 1), (1, 1), (5, 120)])
def test_factorial(n, expected):
    assert factorial(n) == expected

# 4 теста
@pytest.mark.parametrize("n, expected", [(0, 0), (1, 1), (2, 1), (10, 55)])
def test_fib(n, expected):
    assert fib(n) == expected

# 5 тестов
@pytest.mark.parametrize("n", [0, 1, 5, 10, 20])
def test_fib_vs_fast(n):
    assert fib(n) == fib_fast(n)

# 1 тест
def test_fib_fast_large():
    assert fib_fast(100) == 354224848179261915075


# 4 теста
@pytest.mark.parametrize("n, expected", [(0, "0"), (1, "1"), (5, "101"), (8, "1000")])
def test_to_binary(n, expected):
    assert to_binary(n) == expected

# 3 теста (сверка с bin() со слайда)
@pytest.mark.parametrize("n", [0, 15, 64])
def test_to_binary_like_bin(n):
    assert to_binary(n) == bin(n)[2:]

# 1 тест
def test_hanoi_small():
    assert hanoi(1) == [('A', 'C')]
    assert hanoi(2) == [('A', 'B'), ('A', 'C'), ('B', 'C')]

# 2 теста (проверка формулы 2**n - 1 со слайда)
@pytest.mark.parametrize("n", [1, 3])
def test_hanoi_count(n):
    assert len(hanoi(n)) == 2**n - 1