# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: [Hasan Mir]
# Date: [10/11/2026]
# File: hero_builder_part2.py
#
# Description:
# Extends A5's Hero Builder with regex-validated input and
# file-based save/load for a single hero.
# Uses: regex (re), file I/O (open), functions from A5
# =========================================================
import re
import random
def create_hero(name, role="Warrior"):
    return f"{name} the {role}"
def roll_damage(weapon, bonus=0):
    base = random.randint(1,10)
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message
def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1
    else:
        return current_level
# check that the name contains only letters and spaces
def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))

# check that the ID has exactly 3 letters and 3 digits
def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}[0-9]{3}", code))

# check that the email follows a standard email format
def is_valid_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))
loaded = False
try:
    with open("hero_save.txt", "r") as f:
        line = f.read()

    saved_name, saved_role, saved_id, saved_email = line.strip().split(",")

    choice = input(f"Saved hero found. Load {saved_name}? (Y/N): ")

    if choice.upper() == "Y":
        hero = create_hero(saved_name, saved_role)
        print(f"Welcome back, {hero}! (ID: {saved_id}, Email: {saved_email})")
        loaded = True
except FileNotFoundError:
    print("No saved hero found. Let's create one!")
if loaded == False:
    name = input("Enter hero name: ")
    while not is_valid_name(name):
        print("Invalid name -- letters and spaces only. Try again.")
        name = input("Enter hero name: ")
    hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
    while not is_valid_id(hero_id):
        print("Invalid hero ID. Try again.")
        hero_id = input("Enter hero ID (3 letters + 3 digits, e.g. ZAR123): ")
    email = input("Enter guild email: ")
    while not is_valid_email(email):
        print("Invalid email. Try again.")
        email = input("Enter guild email: ")

    role = "Warrior"
    description = create_hero(name)
    print(f"{description} has entered the realm!")

    with open("hero_save.txt", "w") as f:
        f.write(f"{name},{role},{hero_id},{email}")
    print("Hero saved!")
