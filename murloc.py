import string
import subprocess

import level1
import system_actions


def main():
    game_state = "running"
    try:
        while game_state != "quit_the_game":
            subprocess.run("clear", check=False)
            title()
            choice = players_choice(the_menu())
            if choice == "1":
                game_state = level1.level_1()
            elif choice == "2":
                game_state = system_actions.quit_game()
    except KeyboardInterrupt, EOFError:
        print()
        system_actions.quit_game()


def title():
    print("\n    <murloc ascii art>\n")
    print("     === MURLOC ===\n")


def the_menu():
    menu_options = {"start level 1": "1", "quit": "2"}
    print("      == M E N U ==\n")
    for option, value in menu_options.items():
        print(f"{value}) {option}".title())
    print()
    return menu_options


def players_choice(menu_options: dict):
    while True:
        choice = (
            input("~> ")
            .strip()
            .lower()
            .translate(str.maketrans("", "", string.punctuation))
        )
        if choice not in menu_options and choice not in menu_options.values():
            print(
                f"\nMrGlMrGl: MrAhMrGl ArGL.... GlAhrGlMr. <'\"{choice}\" is something strange... Choose an option from the menu please'>\n"
            )
            continue
        if choice in menu_options:
            return menu_options[choice]
        return choice


if __name__ == "__main__":
    main()
