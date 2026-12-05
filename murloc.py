import subprocess


def main():
    subprocess.run("clear", check=False)
    title()
    choice = players_choice(the_menu())
    if choice == "1":
        level_1()
    elif choice == "2":
        quit_game()


def title():
    print()
    print("    <murloc ascii art>      \n")
    print("     === MURLOC ===      \n")


def the_menu():
    menu_options = {"start level 1": "1", "quit": "2"}
    print("      == M E N U ==   ")
    for option, value in menu_options.items():
        print(f"{value}) {option}".title())
    print()
    return menu_options


def players_choice(menu_options: dict):
    while True:
        choice = input("~> ").strip().lower()
        if choice not in menu_options and choice not in menu_options.values():
            print()
            print(
                f"MrGlMrGl: MrAhMrGl ArGL.... GlAhrGlMr. <'\"{choice}\" is something strange... Choose an option from the menu please'>\n"
            )
            continue
        if choice in menu_options:
            return menu_options[choice]
        return choice


def level_1():
    subprocess.run("clear", check=False)
    level_1_story()
    while True:
        choice = input("~> ").lower().strip()
        answer = get_options(choice)
        if answer == "2":
            quit_game()
            break
        print()
        print(answer)
        print()


def level_1_story():
    print(
        """
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    A wave throws a small murloc onto
    the warm sand of a quiet lagoon.
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@\n
"""
    )

    print("MrGlMrGl: MrgGlArh? <'Where am I?'>")


def get_options(choice):
    opts = {
        "dance": "MrGlMrGl wiggles his fins. Nothing happens.",
        "help": "1",
        "quit": "2",
    }
    if choice == "help":
        return get_help(opts)
    if choice not in opts:
        return "MrGlMrGl thinks: he can ask for help, or swim away (quit)."
    return opts[choice]


def get_help(opts: dict):
    the_help = ""
    print("MrGlMrGl: GlArMrMr... <'What can I do.....'>:")
    for key in opts:
        the_help += "- "
        the_help += f"{key}\n".capitalize()
    return the_help.removesuffix("\n")


def quit_game():
    print()
    print("MrGlMrGl: Mrglglgl! <'Bye!'>")
    print()


main()
