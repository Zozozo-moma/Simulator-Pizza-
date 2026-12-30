import random
import time

ingredients = ["сыр", "колбаса", "ананас", "огурец", "шоколад", "рыба", "кот"]

while True:
    pizza = []
    print("\n🍕 Симулятор пиццы!")
    for step in range(3):
        print("Доступные ингредиенты:", ", ".join(ingredients))
        choice = input(f"Выбери ингредиент {step + 1}/3: ").strip().lower()
        if choice not in ingredients:
            choice = random.choice(ingredients)
            print("Неверный выбор! Случайный ингредиент:", choice)
        pizza.append(choice)
        time.sleep(0.3)
    print("\nТвоя пицца:", ", ".join(pizza))
    if "кот" in pizza:
        score, message = 10, "Клиент — кот. Он ест всё."
    elif "ананас" in pizza and "шоколад" in pizza:
        score, message = 1, "Клиент в шоке."
    else:
        score, message = random.randint(1, 10), "Клиент оценил пиццу!"
    print(f"Оценка: {score}/10 — {message}")
    if input("Ещё пиццу? (да/нет) ").strip().lower() != "да":
        print("Пока! 🍕")
        break
