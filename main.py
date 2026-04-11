
import random
import time

class Dragon:
    def __init__(self, name):
        self.name = name
        self.size = 1  # 1: Small, 2: Medium, 3: Large, 4: Ancient
        self.health = 100
        self.attack = 10
        self.flight_speed = 50
        self.experience = 0
        self.level = 1

    def __str__(self):
        sizes = {1: "Маленький", 2: "Средний", 3: "Большой", 4: "Древний"}
        return f"{self.name} (Размер: {sizes[self.size]}, Здоровье: {self.health}, Атака: {self.attack}, Уровень: {self.level})"

    def fly(self):
        print(f"{self.name} взмывает в небо со скоростью {self.flight_speed} км/ч!")
        time.sleep(1)

    def hunt(self):
        print(f"{self.name} отправляется на охоту...")
        time.sleep(2)
        prey_found = random.choice([True, False])
        if prey_found:
            prey_type = random.choice(["Олень", "Кабан", "Медведь"])
            print(f"{self.name} успешно поймал {prey_type}!")
            self.gain_experience(20)
            self.health = min(100 + (self.level * 10), self.health + 20) # Restore some health
        else:
            print(f"{self.name} не нашел добычу.")

    def battle(self, enemy):
        print(f"{self.name} вступает в битву с {enemy['name']}!")
        time.sleep(1)
        while self.health > 0 and enemy['health'] > 0:
            # Dragon attacks
            damage_to_enemy = random.randint(self.attack - 5, self.attack + 5)
            enemy['health'] -= damage_to_enemy
            print(f"{self.name} атакует {enemy['name']}, нанося {damage_to_enemy} урона. У {enemy['name']} осталось {enemy['health']} здоровья.")
            time.sleep(0.5)

            if enemy['health'] <= 0:
                print(f"{self.name} победил {enemy['name']}!")
                self.gain_experience(enemy['experience_reward'])
                break

            # Enemy attacks
            damage_to_dragon = random.randint(enemy['attack'] - 5, enemy['attack'] + 5)
            self.health -= damage_to_dragon
            print(f"{enemy['name']} атакует {self.name}, нанося {damage_to_dragon} урона. У {self.name} осталось {self.health} здоровья.")
            time.sleep(0.5)

            if self.health <= 0:
                print(f"{self.name} был побежден {enemy['name']}...")
                break

    def gain_experience(self, amount):
        self.experience += amount
        print(f"{self.name} получил {amount} опыта.")
        while self.experience >= self.level * 50:
            self.level_up()

    def level_up(self):
        self.level += 1
        self.health += 20
        self.attack += 5
        self.flight_speed += 10
        if self.level % 5 == 0 and self.size < 4:
            self.size += 1
            print(f"Поздравляем! {self.name} вырос до {self.size} размера!")
        print(f"{self.name} достиг {self.level} уровня! Здоровье: {self.health}, Атака: {self.attack}, Скорость полета: {self.flight_speed}")

def main():
    dragon_name = input("Как назовете своего дракона? ")
    my_dragon = Dragon(dragon_name)

    enemies = [
        {"name": "Гоблин", "health": 30, "attack": 5, "experience_reward": 15},
        {"name": "Огр", "health": 70, "attack": 15, "experience_reward": 40},
        {"name": "Грифон", "health": 100, "attack": 20, "experience_reward": 60},
        {"name": "Древний Змей", "health": 150, "attack": 25, "experience_reward": 100}
    ]

    print(f"Добро пожаловать, {my_dragon.name}! Начинается ваше приключение.")

    while my_dragon.health > 0:
        print("\n--- Действия ---")
        print("1. Полет")
        print("2. Охота")
        print("3. Сражение")
        print("4. Статус дракона")
        print("5. Выход")

        choice = input("Выберите действие: ")

        if choice == '1':
            my_dragon.fly()
        elif choice == '2':
            my_dragon.hunt()
        elif choice == '3':
            enemy = random.choice(enemies)
            my_dragon.battle(enemy)
        elif choice == '4':
            print(my_dragon)
        elif choice == '5':
            print("Приключение окончено.")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

    if my_dragon.health <= 0:
        print(f"{my_dragon.name} пал в бою. Игра окончена.")

if __name__ == "__main__":
    main()
