
# Рябчук Лілія
# Лабораторна робота №2
# Варіант 4, рівень 3

try:
    n = int(input("Введіть N: "))

    numbers = list(map(int, input(
        "Введіть числа через кому: "
    ).split(",")))

    if n < 1 or any(x < 1 or x > n for x in numbers):
        print("Некоректні вхідні дані.")
    else:
        fibonacci = set()
        a, b = 1, 1

        while a <= n:
            fibonacci.add(a)
            a, b = b, a + b

        result = [x for x in numbers if x in fibonacci]

        print("Числа Фібоначчі:", result)

except ValueError:
    print("Помилка введення даних.")
