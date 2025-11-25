# Занятие 4
# Задача 1

number =  1
total_sum = 0
while number <= 100:
    total_sum += number
    number +=  1
    print(f"The sum of numbers from 1 to 100 is: {total_sum}")

# Задача 2

number1 = 1
while number1 <= 100:
    if number1 % 2 == 0:  # Если число делится на 2 без остатка
        print(number1)
    number1 += 1

# Задача 3
number2 = 1 

while number2 <= 300:
    print(number2)
    number2 += 2

#Занятие 5
# Задача 1

end_number = int(input("Enter a number greater than or equal to 13:")) #Введите конечное число (не меньше 13)

if end_number < 13:
    print("Error: the final number must be at least 13")
else:
    total_sum = 0
    for i in range(13, end_number + 1):
        total_sum += i
    print(f"The sum of numbers from 13 to {end_number} is: {total_sum}")

# Задача 2

n = int(input("enter a number: "))

for num in range(n + 1):
    if num % 2 == 0:
        print(num)

#  Задача 3

n = int(input("Enter the upper boundary of the range: "))

if n < 0:
    print("Error: please enter a non-negative number!")  # Ошибка: введите неотрицательное число!
else:
    total_sum = 0
    for i in range(0, n + 1):
        if i % 3 == 0: # Проверяем, делится ли число на 3 без остатка)
            total_sum += i  # Добавляем число к сумме
    print(f"The sum of numbers divisible by 3 from 0 to {n} is: {total_sum}")  # Сумма чисел, делящихся на 3 от 0 до {n}, равна: {total_sum}


