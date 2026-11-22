# 1 Факториал
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# 2 числа Фибоначчи
def fib(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)


# 3 быстрые числа Фибоначчи
def fib_fast(n):
    a = 0
    b = 1

    for i in range(n):
        a, b = b, a + b

    return a


# 4 перевод числа в двоичную систему
def to_binary(n):
    if n < 2:
        return str(n)
    return to_binary(n // 2) + str(n % 2)


# 5 ханойские башни
def hanoi(n):
    moves = []

    def solve(n, source, target, auxiliary):
        if n == 1:
            moves.append((source, target))
            return

        solve(n - 1, source, auxiliary, target)
        moves.append((source, target))
        solve(n - 1, auxiliary, target, source)

    if n > 0:
        solve(n, "A", "C", "B")

    return moves