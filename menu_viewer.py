"""
Al Baik Menu Viewer
--------------------
A simple command-line tool to browse Al Baik menu items, categories,
and prices. Menu data is stored locally in menu_data.json and can be
updated any time.

Data reference / source credit: https://albaikmenu.info
"""

import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "menu_data.json")


def load_menu():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def show_categories(menu):
    print("\nAvailable Categories:")
    for i, category in enumerate(menu.keys(), start=1):
        print(f"  {i}. {category}")


def show_items(menu, category):
    items = menu.get(category, [])
    if not items:
        print("No items found in this category.")
        return
    print(f"\n{category} Menu:\n" + "-" * 30)
    for item in items:
        print(f"{item['name']:<25} {item['price']}")


def main():
    menu = load_menu()
    while True:
        show_categories(menu)
        choice = input("\nEnter category number to view items (or 'q' to quit): ").strip()
        if choice.lower() == "q":
            print("Goodbye!")
            break

        categories = list(menu.keys())
        try:
            index = int(choice) - 1
            if 0 <= index < len(categories):
                show_items(menu, categories[index])
            else:
                print("Invalid category number. Try again.")
        except ValueError:
            print("Please enter a valid number or 'q' to quit.")


if __name__ == "__main__":
    main()
