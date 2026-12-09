# Hero Builder Part 3

## What it does

This Python program runs a hero battle simulation and prints a battle report. It uses exception handling for invalid levels and rounds, missing or damaged save files, and zero-round battles. Four test functions check average damage and level progression.

## How to run

Open a terminal in this project folder with Python 3 installed.

```bash
python3 hero_builder_part3.py
```

The program runs its assertion tests at startup. Enter a level from 1 to 20 and a nonnegative number of battle rounds. Without a saved hero in this folder, it uses a guest hero. To reproduce the named hero in the screenshot, first create a fictional hero using A6 and copy the generated `hero_save.txt` into this folder locally. Do not upload the save file.

## Screenshot

![Program running](screenshot.png)

## Discussion prompt

**What is a unit test, and how do teams use automated tests in continuous integration?**

A unit test checks an individual part of a program to make sure it works correctly. Companies use automated tests whenever changes are made to their software to catch errors before they affect users. In my Hero Builder assignment, I used assertions to test functions and check for unexpected results. This helps businesses reduce errors and improve software reliability.

## AI and outside assistance

ChatGPT assisted with the Hero Builder coursework and drafting this README.
