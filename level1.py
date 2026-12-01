
# Рябчук Лілія
# Лабораторна робота №2
# Варіант 4, рівень 1

import random

numbers = [round(random.uniform(-10, 10), 2)
           for i in range(15)]

print("Початковий список:")
print(numbers)

numbers.sort(reverse=True)

print("Список за спаданням:")
print(numbers)

print("Елементи з непарними індексами:")
print(numbers[1::2])
