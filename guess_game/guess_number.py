import random

def guess_the_number():
    
    print("Выберите уровень сложности:")
    print("1 — Лёгкий (10 попыток, диапазон 1–500)")
    print("2 — Сложный (5 попыток, диапазон 1–500)")

    
    while True:
        try:
            choice = int(input("Введите 1 или 2: "))
            if choice == 1:
                max_attempts = 10
                break
            elif choice == 2:
                max_attempts = 5
                break
            else:
                print("Пожалуйста, введите 1 или 2.")
        except ValueError:
            print("Пожалуйста, введите число 1 или 2.")

    
    number_to_guess = random.randint(1, 500)
    attempts = 0

    print(f"\nОтлично! У вас {max_attempts} попыток.")
    print("Я загадал число от 1 до 500. Попробуйте угадать!")

    while attempts < max_attempts:
        try:
            
            user_guess = int(input("Введите ваше предположение: "))
            attempts += 1
            remaining_attempts = max_attempts - attempts

            if user_guess < number_to_guess:
                print(f"Загаданное число больше. Осталось попыток: {remaining_attempts}")
            elif user_guess > number_to_guess:
                print(f"Загаданное число меньше. Осталось попыток: {remaining_attempts}")
            else:
                print(f"Поздравляю! Вы угадали число {number_to_guess} за {attempts} попыток.")
                return  
        except ValueError:
            
            print(f"Пожалуйста, введите целое число. Осталось попыток: {remaining_attempts}")

    
    print(f"К сожалению, вы проиграли. Загаданное число было: {number_to_guess}")


guess_the_number()