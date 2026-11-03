def area(a, b=None):
    return a * a if b is None else a * b

def fib(n):
    return n if n <= 1 else fib(n - 1) + fib(n - 2)

def second_max(lst):
    if len(lst) < 2: return None
    f = s = float('-inf')
    for x in lst:
        if x > f: s, f = f, x
        elif x > s and x != f: s = x
    return s if s != float('-inf') else None

def gcd(a, b):
    while b: a, b = b, a % b
    return abs(a)

def unique_sorted(lst):
    return sorted(set(lst))

def word_count(text):
    words = "".join(c.lower() if c.isalnum() or c.isspace() else " " for c in text).split()
    res = {}
    for w in words: res[w] = res.get(w, 0) + 1
    return res

def is_valid_email(s):
    if s.count('@') != 1: return False
    l, d = s.split('@')
    if not l or not d or '.' not in d or d.startswith('.') or d.endswith('.'): return False
    return True

def initials(s):
    return "".join(p[0].upper() + "." for p in s.split() if p)

assert area(5) == 25
assert area(4, 6) == 24
assert fib(0) == 0
assert fib(7) == 13
assert second_max([10, 20, 4, 45, 99]) == 45
assert second_max([5, 5, 5]) is None
assert gcd(48, 18) == 6
assert unique_sorted([3, 1, 2, 3, 2, 4]) == [1, 2, 3, 4]
assert word_count("Кот и собака, кот!") == {"кот": 2, "и": 1, "собака": 1}
assert is_valid_email("user@mail.ru") is True
assert is_valid_email("user@mail") is False
assert initials("иван петрович сидоров") == "И.П.С."