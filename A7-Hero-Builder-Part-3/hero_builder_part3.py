# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 7: Hero Builder Part 3
# Student Name: Hasan Mir
# Date: 11/4/26
# File: hero_builder_part3.py
# Description:
# Makes Hero Builder crash-proof with exceptions and
# assertions, and proves it with plain assert tests.
# Uses: try/except/else/finally, raise, assert, file I/O
# =========================================================
#
# DEBUG NOTE:
# Bug: My test_level_up function called itself instead of level_up.
# I found the problem by reading the error traceback.
# I fixed it by changing test_level_up to level_up in the asserts.

import random

SAVE_FILE = "hero_save.txt"

def roll_damage(weapon, bonus):
    assert bonus >= 0, "Bonus can't be negative"
    weapon_ranges = {
        "sword": (1, 8),
        "bow": (1, 6),
        "staff": (1, 4)
    }
    weapon = weapon.lower()
    if weapon not in weapon_ranges:
        raise ValueError("Unknown weapon.")  
    roll = random.randint(*weapon_ranges[weapon])
    damage = roll + bonus
    message = f"{weapon.title()} deals {roll} + {bonus} bonus = {damage} damage!"
    return damage, message

def level_up(level, experience):
    """Increase the level once for each 100 experience points earned."""
    return min(20, level + experience // 100)

# Exceptions handle invalid user input instead of crashing.
def get_level():
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            if not 1 <= level <= 20:
                raise ValueError("Level must be between 1 and 20.")
            return level
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")

def get_rounds():
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError("Rounds cannot be negative.")
            return rounds
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")

# Assert checks a bug in our code, not user input.
def average_damage(total, rounds):
    assert total >= 0, "Total damage can't be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        return 0

def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()
        name, role, hero_id, email = line.split(",")
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
    else:
        hero = {"name": name, "role": role}
    finally:
        print("Guild records check complete.")
    return hero

def run_battle(weapon, bonus, rounds):
    total = 0
    for n in range(1, rounds + 1):
        damage, message = roll_damage(weapon, bonus)
        print(f"Round {n}: {message}")
        total = total + damage
    return total

def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")

# Plain assert tests. No input() in tests.
def test_average_normal():
    assert average_damage(30, 3) == 10

def test_average_zero_rounds():
    assert average_damage(25, 0) == 0

def test_average_negative_total():
    raised = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        raised = True
    assert raised, "Negative total should have raised AssertionError"

def test_level_up():
    assert level_up(1, 100) == 2
    assert level_up(1, 50) == 1

def run_tests():
    test_average_normal()
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up()
    print("All tests passed!")

def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero(SAVE_FILE)
    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total * 10)
    print_report(hero, level, rounds, total, average, new_level)

main()
