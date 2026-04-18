# 1
"""
name = input("Введіть ваше ім'я: ")
age = input("Введіть ваш вік: ")

print(f"Привіт {name}, тобі {age}!")
"""


# 2
"""
age = int(input("Введіть ваш вік: "))

if age > 18:
    print("Вхід дозволено!")
else:
    print("Вхід заборонено!")
"""
#3
"""
import random

number = random.randint(1, 10)
attempts = 3

for i in range(attempts):
    guess = int(input("Вгадай число від 1 до 10: "))

    if guess > number:
        print("Менше")
    elif guess < number:
        print("Більше")
    else:
        print("Вітаю! Ви вгадали!")
        break
else:
    print(f"Ви програли. Загадане число було: {number}")
"""

#4
"""
start = int(input("Від якого числа: "))
end = int(input("До якого числа: "))

for i in range(start, end + 1):
    print(i, end=" ")
"""
#5
"""
n = int(input("Введіть число n: "))

for i in range(n, 0, -1):
    if i % 2 == 0:
        print(i, end=" ")
"""
#6
"""
n = int(input("Введіть число: "))
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print("Факторіал:", factorial)
"""
#7
"""
score = int(input("Введіть кількість балів: "))

if 0 <= score <= 49:
    print("Незадовільно")
elif 50 <= score <= 69:
    print("Задовільно")
elif 70 <= score <= 89:
    print("Добре")
elif 90 <= score <= 100:
    print("Відмінно")
else:
    print("Некоректне значення")
"""
#8
"""
a = float(input("Введіть число a: "))
b = float(input("Введіть число b: "))
operation = input("Введіть операцію (+, -, *, /): ")

if operation == "+":
    print("Результат:", a + b)
elif operation == "-":
    print("Результат:", a - b)
elif operation == "*":
    print("Результат:", a * b)
elif operation == "/":
    if b == 0:
        print("Ділення на нуль")
    else:
        print("Результат:", a / b)
else:
    print("Невідома операція")
"""