import random


class Warrior:

    def __init__(self, name):

        self.name = name
        self.health = 100
        self.armor = 50
        self.stamina = 100

    def attack(self):

        if self.stamina >= 10:
            self.stamina -= 10
            return True
        return False

    def defend(self):

        return True

    def take_damage(self, health_damage, armor_damage=0):

        if self.armor > 0:
            self.armor -= armor_damage
            if self.armor < 0:
                self.armor = 0

        self.health -= health_damage
        if self.health < 0:
            self.health = 0

    def is_defeated(self):

        return self.health <= 10

    def get_attack_damage(self):

        if self.stamina > 0:
            return random.randint(10, 30)
        else:
            return random.randint(0, 10)

    def __str__(self):

        return f"{self.name} [Здоровье: {self.health}, Броня: {self.armor}, Выносливость: {self.stamina}]"


def main():
    warrior1 = Warrior("Воин 1")
    warrior2 = Warrior("Воин 2")

    print("Начинается сражение")
    print(f"{warrior1}")
    print(f"{warrior2}")

    round_number = 1

    while warrior1.health > 10 and warrior2.health > 10:
        print(f"\n Раунд {round_number}")

        action1 = random.choice(['attack', 'defend'])
        action2 = random.choice(['attack', 'defend'])

        print(f"{warrior1.name}: {action1}")
        print(f"{warrior2.name}: {action2}")

        if action1 == 'attack' and action2 == 'attack':
            if warrior1.attack() and warrior2.attack():
                damage1 = warrior2.get_attack_damage()
                damage2 = warrior1.get_attack_damage()

                warrior1.take_damage(damage1)
                warrior2.take_damage(damage2)

                print(f" Оба атакуют!")
                print(f"   {warrior1.name} получает {damage1} урона")
                print(f"   {warrior2.name} получает {damage2} урона")

        elif action1 == 'attack' and action2 == 'defend':
            if warrior1.attack() and warrior2.defend():
                if warrior2.armor > 0:
                    health_damage = random.randint(0, 20)
                    armor_damage = random.randint(0, 10)
                    warrior2.take_damage(health_damage, armor_damage)
                    print(f"  {warrior1.name} атакует, {warrior2.name} защищается")
                    print(f"   {warrior2.name} теряет {health_damage} здоровья и {armor_damage} брони")
                else:
                    health_damage = random.randint(10, 30)
                    warrior2.take_damage(health_damage)
                    print(f" {warrior1.name} атакует, {warrior2.name} защищается (броня сломана!)")
                    print(f"   {warrior2.name} теряет {health_damage} здоровья")

        elif action1 == 'defend' and action2 == 'attack':
            if warrior1.defend() and warrior2.attack():
                if warrior1.armor > 0:
                    health_damage = random.randint(0, 20)
                    armor_damage = random.randint(0, 10)
                    warrior1.take_damage(health_damage, armor_damage)
                    print(f" {warrior2.name} атакует, {warrior1.name} защищается")
                    print(f"   {warrior1.name} теряет {health_damage} здоровья и {armor_damage} брони")
                else:
                    health_damage = random.randint(10, 30)
                    warrior1.take_damage(health_damage)
                    print(f" {warrior2.name} атакует, {warrior1.name} защищается (броня сломана!)")
                    print(f"   {warrior1.name} теряет {health_damage} здоровья")

        else:
            print(f"  Оба защищаются - без потерь")

        print(f"\n После этого раунда:")
        print(f"   {warrior1}")
        print(f"   {warrior2}")

        round_number += 1

    print("\n Бой завершен")

    if warrior1.health <= 10 and warrior2.health <= 10:
        loser = random.choice([warrior1, warrior2])
        winner = warrior2 if loser == warrior1 else warrior1
    elif warrior1.health <= 10:
        loser, winner = warrior1, warrior2
    else:
        loser, winner = warrior2, warrior1

    print(f" Победитель: {winner.name}")
    print(f" Проигравший: {loser.name} (здоровье: {loser.health})")


    decision = input("Убить проигравшего? (да/нет): ").lower().strip()

    if decision in ['да', 'yes', '', 'д']:
        print(f"{loser.name} был казнен")
    else:
        print(f"{loser.name} был помилован")


if __name__ == "__main__":
    main()