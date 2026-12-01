
# Рябчук Лілія
# Лабораторна робота №2
# Варіант 4, рівень 2

try:
    n = int(input("Введіть розмір матриці: "))

    if n <= 0:
        raise ValueError

    numbers = list(map(int, input(
        "Введіть числа через пробіл: "
    ).split()))

    if len(numbers) != n * n:
        print("Некоректна кількість чисел.")
    else:
        matrix = [
            numbers[i*n:(i+1)*n]
            for i in range(n)
        ]

        print("Матриця:")
        for row in matrix:
            print(*row)

        symmetric = True

        for i in range(n):
            for j in range(n):
                if matrix[i][j] != matrix[n-1-j][n-1-i]:
                    symmetric = False

        if symmetric:
            print("Матриця симетрична відносно побічної діагоналі.")
        else:
            print("Матриця несиметрична.")

except ValueError:
    print("Помилка введення даних.")
