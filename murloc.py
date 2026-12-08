import string
import subprocess


def main():
    try:
        subprocess.run("clear", check=False)
        title()
        choice = players_choice(the_menu())
        if choice == "1":
            level_1()
        elif choice == "2":
            quit_game()
    except KeyboardInterrupt, EOFError:
        print()
        quit_game()


def title():
    print("\n    <murloc ascii art>      \n")
    print("     === MURLOC ===      \n")


def the_menu():
    menu_options = {"start level 1": "1", "quit": "2"}
    print("      == M E N U ==   \n")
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


def level_1():
    subprocess.run("clear", check=False)
    level_1_story()
    current_state = {
        "current_location": "lagoon",
        "looked_around_at": [],
        "visited_locations": ["lagoon"],
        "what_murloc_sees": [],
        "where_murloc_can_go": [],
        "unlocked_actions": ["look around", "help", "quit"],
        "bag": "Empty",
        "storage": "Empty",
        "game_running": True,
        "actions": {
            "look around": look_around,
            "go to": go_to,
            "help": print_help,
            "quit": quit_game,
        },
        "hidden_actions": {
            "dance": dance,
            "joke": joke,
            "where am i": where_am_i,
            "locs": locs,
        },
    }
    while current_state["game_running"]:
        choice = (
            input("~> ")
            .lower()
            .strip()
            .translate(str.maketrans("", "", string.punctuation))
        )
        answer, argument = get_options(choice, current_state)
        if callable(answer):
            answer(current_state, argument)
        elif isinstance(answer, str):
            print(answer)


def level_1_story():
    print(
        """
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    A wave throws a small murloc onto
    the warm sand of a quiet lagoon.
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
"""
    )
    print("   MrGlMrGl: MrgGlArh? <'Where am I?'>\n")


def get_options(choice, current_state):
    for key in current_state["actions"]:
        if choice.startswith(f"{key} "):
            command = key
            argument = choice.removeprefix(f"{key} ").strip()
            if command in current_state["unlocked_actions"]:
                return current_state["actions"][command], argument
            return unknown_command, None
        elif choice == key:
            command = key
            argument = None
            if command in current_state["unlocked_actions"]:
                return current_state["actions"][command], argument
            return unknown_command, None

    for key in current_state["hidden_actions"]:
        if choice.startswith(f"{key} "):
            command = key
            argument = choice.removeprefix(f"{key} ").strip()
            return current_state["hidden_actions"][command], argument
        elif choice == key:
            command = key
            argument = None
            return current_state["hidden_actions"][command], argument
    return unknown_command, None


def unknown_command(current_state, argument):
    print("\nMrGlMrGl thinks: he can ask for help, or swim away (quit).\n")


def print_help(current_state, argument):
    the_help = ""
    print("\nMrGlMrGl: GlArMrMr... <'What can I do...'>:\n")
    for key in current_state["actions"]:
        if key not in current_state["unlocked_actions"]:
            continue
        the_help += "- "
        if key == "go to":
            the_help += f"{key.capitalize()} <location>\n"
            continue
        the_help += f"{key}\n".capitalize()
    print(the_help)


def look_around(current_state, argument):
    check_locations(current_state)
    if "lagoon" in current_state["what_murloc_sees"]:
        print("\nI see a Lagoon.\n")
    if "bamboo forest" in current_state["what_murloc_sees"]:
        print("\nI see the Bamboo Forest nearby.")
    if "sea" in current_state["what_murloc_sees"]:
        print("\nI see the Sea.")
    if (
        "old camp" in current_state["what_murloc_sees"]
        and current_state["current_location"] == "lagoon"
    ):
        print("\nI see an Old Camp from Lagoon. Do not see the path.")
    elif (
        "old camp" in current_state["what_murloc_sees"]
        and current_state["current_location"] != "lagoon"
    ):
        print("\nI see the old camp.")
    if "reed field" in current_state["what_murloc_sees"]:
        print("\nI see the reed field.")
    if current_state["current_location"] not in current_state["looked_around_at"]:
        current_state["looked_around_at"].append(current_state["current_location"])
    if "go to" not in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].append("go to")
        print("\nNew actions are available!")
    print()


def check_locations(current_state):
    world_map = {
        "sea": ["lagoon"],
        "lagoon": ["sea", "bamboo forest"],
        "bamboo forest": ["lagoon", "old camp", "reed field"],
        "old camp": ["bamboo forest", "reed field"],
        "reed field": ["old camp", "bamboo forest"],
    }
    what_can_be_seen = {
        "sea": ["lagoon", "bamboo forest"],
        "lagoon": ["sea", "bamboo forest", "old camp"],
        "bamboo forest": ["old camp", "reed field"],
        "old camp": ["bamboo forest", "reed field", "lagoon", "sea"],
        "reed field": ["old camp", "bamboo forest"],
    }
    current_state["what_murloc_sees"] = what_can_be_seen[
        current_state["current_location"]
    ]
    current_state["where_murloc_can_go"] = world_map[current_state["current_location"]]


def go_to(current_state, argument):
    location_choice = argument
    if location_choice is None:
        print("\nWhere to?\n")
        return
    if location_choice not in current_state["where_murloc_can_go"]:
        print(
            f"\nMrGlMrGl: MrGlArh! <'I cannot go to \"{location_choice.title()}\"'>\n"
        )
        return
    if location_choice == current_state["current_location"]:
        print("\nI'm already here!\n")
        return
    have_murloc_been_here(current_state, location_choice)
    print(f"\nI'm in {current_state['current_location']} now.\n")


def have_murloc_been_here(current_state, location_choice):
    if location_choice in current_state["visited_locations"]:
        if location_choice in current_state["looked_around_at"]:
            current_state["current_location"] = location_choice
            check_locations(current_state)
            return
        current_state["what_murloc_sees"] = []
        current_state["where_murloc_can_go"] = [current_state["current_location"]]
        current_state["current_location"] = location_choice

    elif location_choice not in current_state["visited_locations"]:
        current_state["what_murloc_sees"] = []
        current_state["where_murloc_can_go"] = [current_state["current_location"]]
        current_state["visited_locations"].append(location_choice)
        current_state["current_location"] = location_choice


def where_am_i(current_state, argument):
    print(f"\n{current_state['current_location']}\n")


def dance(current_state, argument):
    print("\nMrGlMrGl wiggles his fins. Nothing happens.\n")


def joke(current_state, argument):
    print("\nTelling a joke. Ha-ha-ha\n")


def locs(current_state, argument):
    print(current_state["where_murloc_can_go"])


def quit_game(current_state=None, argument=None):
    print("\nMrGlMrGl: MrgArh! <'Bye!'>\n")
    if current_state is not None:
        current_state["game_running"] = False


main()
