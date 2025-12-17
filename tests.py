import unittest
import sys
import os
import random

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import Warrior


class TestWarrior(unittest.TestCase):

    def test_warrior_creation(self):
        warrior = Warrior("Воин")
        self.assertEqual(warrior.health, 100)
        self.assertEqual(warrior.armor, 50)
        self.assertEqual(warrior.stamina, 100)

    def test_attack(self):
        warrior = Warrior("Воин")

        # Успешная атака
        result = warrior.attack()
        self.assertTrue(result)
        self.assertEqual(warrior.stamina, 90)

        # Недостаточно здоровья
        warrior.stamina = 5
        result = warrior.attack()
        self.assertFalse(result)
        self.assertEqual(warrior.stamina, 5)

    def test_take_damage(self):
        warrior = Warrior("Воин")

        # Урон по здоровью и броне
        warrior.take_damage(20, 10)
        self.assertEqual(warrior.health, 80)
        self.assertEqual(warrior.armor, 40)

        # Только по здоровью
        warrior.take_damage(15)
        self.assertEqual(warrior.health, 65)
        self.assertEqual(warrior.armor, 40)

    def test_is_defeated(self):
        warrior = Warrior("Воин")

        warrior.health = 15
        self.assertFalse(warrior.is_defeated())

        warrior.health = 10
        self.assertTrue(warrior.is_defeated())

        warrior.health = 5
        self.assertTrue(warrior.is_defeated())

    def test_get_attack_damage(self):
        warrior = Warrior("Воин")

        # С выносливостью
        damage = warrior.get_attack_damage()
        self.assertTrue(10 <= damage <= 30)

        # Без выносливости
        warrior.stamina = 0
        damage = warrior.get_attack_damage()
        self.assertTrue(0 <= damage <= 10)


if __name__ == '__main__':
    unittest.main()