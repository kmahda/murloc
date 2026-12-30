import string
import subprocess

import general_actions
import quest_rules
import system_actions


def level_1():
    subprocess.run("clear", check=False)
    level_1_story()
    current_state = {
        "house_quest_received": False,
        "current_location": "lagoon",
        "looked_around_at": [],
        "visited_locations": ["lagoon"],
        "what_murloc_sees": [],
        "where_murloc_can_go": [],
        "unlocked_actions": ["look around", "help", "quit", "open the bag"],
        "known_actions": ["look around", "help", "quit", "open the bag"],
        "does_murloc_wear_a_bag": False,
        "bag": {},
        "bag_limit": 4,
        "items_in_the_bag": 0,
        "storage": "Empty",
        "game_running": True,
        "actions": {
            "quests": general_actions.print_quests,
            "look around": general_actions.look_around,
            "walk around": general_actions.walk_around,
            "swim around": general_actions.swim_around,
            "search the area": general_actions.search,
            "build a house": build_a_house,
            "open the bag": general_actions.open_the_bag,
            "collect": general_actions.collect,
            "inspect": general_actions.inspect,
            "drop": general_actions.drop,
            "go to": general_actions.go_to,
            "help": system_actions.print_help,
            "quit": system_actions.quit_game,
        },
        "hidden_actions": {
            "dance": general_actions.dance,
            "joke": general_actions.joke,
            "where am i": general_actions.where_am_i,
            "locs": general_actions.locs,
        },
        "items_per_area": {
            "sea": ["shell", "stone"],
            "bamboo forest": ["bamboo", "stone"],
            "reed field": ["reed", "stone"],
            "old camp": ["rope"],
            "lagoon": ["bag"],
        },
        "found_items": [],
        "searched_here": False,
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
            response = answer(current_state, argument)
            if response == "quit_the_game":
                return "quit_the_game"
        elif isinstance(answer, str):
            print(answer)
    return "back_to_menu"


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
            return system_actions.unknown_command, None
        elif choice == key:
            command = key
            argument = None
            if command in current_state["unlocked_actions"]:
                return current_state["actions"][command], argument
            return system_actions.unknown_command, None

    for key in current_state["hidden_actions"]:
        if choice.startswith(f"{key} "):
            command = key
            argument = choice.removeprefix(f"{key} ").strip()
            return current_state["hidden_actions"][command], argument
        elif choice == key:
            command = key
            argument = None
            return current_state["hidden_actions"][command], argument
    return system_actions.unknown_command, None


def build_a_house(current_state, argument):
    if "drop" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("drop")
    if "inspect" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("inspect")
    if current_state["current_location"] != "lagoon":
        print("I won't build in this location.")
        return
    if 0 < quest_rules.can_murloc_finish_a_house(current_state, argument) < 21:
        print("I still need more materials.")
        return
    elif quest_rules.can_murloc_finish_a_house(current_state, argument) == 0:
        print("I don't have enough materials to try...")
        return
    print("success description.\nThe End.\n")
    current_state["game_running"] = False
    input("Type anything to go back to menu: ")
