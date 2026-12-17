"""Точка входу лабораторної роботи 4."""
from circle_area import circle_area
from colored_message import colored_message
from current_date import current_date
from dataframe_summary import dataframe_summary
from emoji_text import emoji_text
from fake_person import fake_person
from fetch_status import fetch_status
from json_pretty import json_pretty
from make_slug import make_slug
from matrix_stats import matrix_stats
from progress_loop import progress_loop
from random_numbers import random_numbers
from rich_table import rich_table
from text_hash import text_hash
from yaml_dump import yaml_dump


def main() -> None:
    """Викликає всі функції та друкує результати."""
    print("--- Сторонні бібліотеки ---")
    print("requests:", fetch_status("https://api.github.com"))
    print("numpy:", matrix_stats())
    print("pandas:\n", dataframe_summary({"age": [18, 20, 22, 25]}))
    print("colorama:", colored_message("Привіт, світе!"))
    print("tqdm:", progress_loop(100000))
    print("PyYAML:\n" + yaml_dump({"lab": 4, "lang": "Python"}))
    print("Faker:", fake_person())
    print("emoji:", emoji_text("Python це :thumbs_up:"))
    print("slugify:", make_slug("Лабораторна робота 4"))
    rich_table([("Олена", 95), ("Іван", 88)])

    print("--- Вбудовані бібліотеки ---")
    print("random:", random_numbers())
    print("datetime:", current_date())
    print("json:\n" + json_pretty({"назва": "лаба", "номер": 4}))
    print("math:", circle_area(5))
    print("hashlib:", text_hash("lab4"))


if __name__ == "__main__":
    main()
