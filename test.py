roles = {1, 2, 3, 4}
print("\nВыберите роль:")
print("1.Программирование")
print("2.Изучение языков")
print("3.Генерация идей")
print("4.Помощь в обучении")
role = int(input("Ваш выбор: "))
if role == 1:
    instruction = "Ты помощник по программированию."
elif role == 2:
    instruction = "Ты помощник по изучению языков."
elif role == 3:
    instruction = "Ты генератор идей."
elif role == 4:
    instruction = "Ты помощник в обучении."
else:
    print("Неверный выбор!")