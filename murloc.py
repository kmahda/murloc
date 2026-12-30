import random
import string
import subprocess


def main():
    game_state = "running"
    try:
        while game_state != "quit_the_game":
            subprocess.run("clear", check=False)
            title()
            choice = players_choice(the_menu())
            if choice == "1":
                game_state = level_1()
            elif choice == "2":
                game_state = quit_game()
    except KeyboardInterrupt, EOFError:
        print()
        quit_game()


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
            "quests": print_quests,
            "look around": look_around,
            "walk around": walk_around,
            "swim around": swim_around,
            "search the area": search,
            "build a house": build_a_house,
            "open the bag": open_the_bag,
            "collect": collect,
            "inspect": inspect,
            "drop": drop,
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
    print(f"\n{wrong_input_reply()}\n")


def print_help(current_state, argument):
    the_help = ""
    print("\nMrGlMrGl: GlArMrMr... <'What can I do...'>:\n")
    for key in current_state["actions"]:
        if key not in current_state["unlocked_actions"]:
            continue
        if key == "go to":
            the_help += f"- {key.capitalize()} <location>\n"
            continue
        elif key == "drop" or key == "inspect":
            if not current_state["does_murloc_wear_a_bag"]:
                the_help += f"- {key.capitalize()} <item in hands>\n"
                continue
            the_help += f"- {key.capitalize()} <item from the bag>\n"
            continue
        elif key == "collect":
            the_help += f"- {key.capitalize()} <item>\n"
            continue
        elif (
            current_state["current_location"] == "sea"
            and key == "walk around"
            or current_state["current_location"] != "sea"
            and key == "swim around"
        ):
            continue
        the_help += f"- {key.capitalize()}\n"
    print(the_help)


def quests(current_state, argument):
    quest_descriptions = {
        "new home": "quest description",
    }
    quest_requirements = {
        "new home": {"bamboo": 6, "reed": 4, "stone": 5, "rope": 2, "shell": 4}
    }
    quest_completion = {
        "new home": False,
    }
    return quest_descriptions, quest_requirements, quest_completion


def print_quests(current_state, argument):
    quest_descriptions, _quest_requirements, quest_completion = quests(
        current_state, argument
    )
    print("Your quests:")
    for quest_name in quest_descriptions:
        if not quest_completion[quest_name]:
            print(
                f"{quest_name.title()}: {quest_descriptions[quest_name].capitalize()}"
            )
        elif quest_completion[quest_name]:
            print(f"{quest_name.title()}: Completed.")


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
        if (
            "walk around" not in current_state["unlocked_actions"]
            or "swim around" not in current_state["unlocked_actions"]
        ):
            current_state["unlocked_actions"].append("walk around")
            current_state["unlocked_actions"].append("swim around")
            if (
                "walk around" not in current_state["known_actions"]
                or "swim around" not in current_state["known_actions"]
            ):
                current_state["known_actions"].append("walk around")
                current_state["known_actions"].append("swim around")
                print("\nNew actions are available!")
    if "drop" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("drop")
    if "inspect" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("inspect")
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
    if location_choice == current_state["current_location"]:
        print("\nI'm already here!\n")
        return
    if location_choice not in current_state["where_murloc_can_go"]:
        print(
            f"\nMrGlMrGl: MrGlArh! <'I cannot go to \"{location_choice.title()}\"'>\n"
        )
        return
    have_murloc_been_here(current_state, location_choice)
    if current_state["found_items"] != []:
        output = "You left behind "
        for item in current_state["found_items"]:
            output += f"{item}, "
        print(output[:-2] + ".\n")
        current_state["found_items"] = []
    if "collect" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("collect")
    if "drop" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("drop")
    if "inspect" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("inspect")
    current_state["searched_here"] = False
    print(f"\nI'm in {current_state['current_location']} now.\n")
    if (
        can_murloc_build(current_state, argument)
        and "build a house" not in current_state["unlocked_actions"]
    ):
        current_state["unlocked_actions"].append("build a house")
        if "build a house" not in current_state["known_actions"]:
            current_state["known_actions"].append("build a house")
            print("\nNew actions are available!\n")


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


def open_the_bag(current_state, argument):
    if current_state["bag"] == {} and current_state["does_murloc_wear_a_bag"]:
        print(
            "\nI see a tiny hole on the bottom, but it seems okay. The bag is empty.\n"
        )
        return
    elif current_state["bag"] == {} and not current_state["does_murloc_wear_a_bag"]:
        print("\nMy bag is empty... Oh, I don't have a bag, actually.\n")
        return
    if not current_state["does_murloc_wear_a_bag"]:
        print("\nOh, I don't have a bag, actually... I'm carrying all in hands.")
    print()
    for key, value in current_state["bag"].items():
        print(f"{key}: {value}")
    print()
    if "drop" not in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].append("drop")
    if "inspect" not in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].append("inspect")
    if (
        "drop" not in current_state["known_actions"]
        and "inspect" not in current_state["known_actions"]
    ):
        current_state["known_actions"].append("drop")
        current_state["known_actions"].append("inspect")
        print("\nNew actions are available!\n")


def search(current_state, argument):
    if "drop" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("drop")
    if "inspect" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("inspect")
    if current_state["found_items"] == [] and current_state["searched_here"]:
        print("\nI've searched this area and there is nothing in here.\n")
        return
    elif current_state["found_items"] != [] and current_state["searched_here"]:
        output = "\nI've already searched this area and I still see: "
        for item in current_state["found_items"]:
            output += f"{item}, "
        print(output[:-2] + ".\n")
        return
    current_state["found_items"] = current_state["items_per_area"][
        current_state["current_location"]
    ].copy()
    if current_state["found_items"] == []:
        print("\nI've searched this area and there is nothing in here.\n")
        return
    current_state["unlocked_actions"].append("collect")
    output = "\nYou've found: "
    for item in current_state["found_items"]:
        output += f"{item}, "
    print(output[:-2] + ".\n")
    current_state["searched_here"] = True
    if "collect" not in current_state["known_actions"]:
        current_state["known_actions"].append("collect")
        print("\nNew actions are available!\n")


def collect(current_state, argument):
    if argument is None:
        print("\nI'm wondering... What should I collect?\n")
        return
    item = argument
    if item not in current_state["found_items"]:
        print(f"\nThere is no {item} here.\n")
        return
    if (
        item == "bag"
        and not current_state["does_murloc_wear_a_bag"]
        and current_state["current_location"] == "lagoon"
    ):
        current_state["does_murloc_wear_a_bag"] = True
        current_state["items_per_area"]["lagoon"].remove("bag")
        current_state["found_items"].remove("bag")
        current_state["bag_limit"] = 22
        current_state["bag"]["strange recipe"] = 1
        current_state["items_in_the_bag"] += 1
        print("I have a bag now. I can finally carry everything in it.")
        return
    if current_state["items_in_the_bag"] == current_state["bag_limit"]:
        if not current_state["does_murloc_wear_a_bag"]:
            print("My hands are full. What if I had a bag...")
            return
        print("My bag is full.")
        return
    if item not in current_state["bag"]:
        current_state["bag"][item] = 1
        current_state["items_in_the_bag"] += 1
    else:
        current_state["bag"][item] += 1
        current_state["items_in_the_bag"] += 1
    current_state["found_items"].remove(item)
    if not current_state["does_murloc_wear_a_bag"]:
        print(f"\nI have {item} in hands.\n")
    else:
        print(f"\nYou've put {item} in the bag.\n")


def inspect(current_state, argument):
    if argument is None:
        print("\nInspecting... But what? That's a good question.\n")
        return
    item = argument
    if item not in current_state["bag"] and current_state["does_murloc_wear_a_bag"]:
        print(f"\nThere is no {item} in the bag.\n")
        return
    elif (
        item not in current_state["bag"] and not current_state["does_murloc_wear_a_bag"]
    ):
        print(f"\nI don't have a {item}.\n")
        return
    print(items_descriptions(current_state, argument))
    if item == "strange recipe" and not current_state["house_quest_received"]:
        current_state["house_quest_received"] = True
        current_state["unlocked_actions"].append("quests")
        print("\nNew quest available!\n")
        if (
            can_murloc_build(current_state, argument)
            and "build a house" not in current_state["unlocked_actions"]
        ):
            current_state["unlocked_actions"].append("build a house")
            if "build a house" not in current_state["known_actions"]:
                current_state["known_actions"].append("build a house")
                print("\nNew actions are available!\n")


def drop(current_state, argument):
    if argument is None:
        print("\nI'm wondering... What should I drop?\n")
        return
    item = argument
    if item not in current_state["bag"] and current_state["does_murloc_wear_a_bag"]:
        print(f"\nThere is no {item} in the bag.\n")
        return
    elif (
        item not in current_state["bag"] and not current_state["does_murloc_wear_a_bag"]
    ):
        print(f"\nI don't have a {item}.\n")
        return
    if item == "strange recipe":
        print("I can't drop a quest item.\n")
        return
    current_state["bag"][item] -= 1
    current_state["items_in_the_bag"] -= 1
    if current_state["bag"][item] == 0:
        current_state["bag"].pop(item)
    if current_state["bag"] == {}:
        current_state["unlocked_actions"].remove("drop")
        current_state["unlocked_actions"].remove("inspect")
    print(f"\n{item.title()} is dropped.\n")


def walk_around(current_state, argument, from_the_sea=False):
    if current_state["current_location"] == "sea" and not from_the_sea:
        print("\nCan't walk in the sea. I can swim, though.\n")
        return
    if current_state["found_items"] != []:
        output = "You left behind "
        for item in current_state["found_items"]:
            output += f"{item}, "
        print(output[:-2] + ".\n")
        current_state["found_items"] = []
    if "collect" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("collect")
    if "drop" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("drop")
    if "inspect" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("inspect")

    current_state["searched_here"] = False
    if from_the_sea:
        print("\nDescribing swimming round process and the view.\n")
    else:
        print("\nWalking around and describing the area.\n")
    if "search the area" not in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].append("search the area")
        if "search the area" not in current_state["known_actions"]:
            current_state["known_actions"].append("search the area")
            print("New actions are available!\n")


def swim_around(current_state, argument):
    if current_state["current_location"] != "sea":
        print("\nCan't swim here. I can walk, though.\n")
        return
    walk_around(current_state, None, True)


def build_a_house(current_state, argument):
    if "drop" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("drop")
    if "inspect" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("inspect")
    if current_state["current_location"] != "lagoon":
        print("I won't build in this location.")
        return
    if 0 < can_murloc_finish_a_house(current_state, argument) < 21:
        print("I still need more materials.")
        return
    elif can_murloc_finish_a_house(current_state, argument) == 0:
        print("I don't have enough materials to try...")
        return
    print("success description.\nThe End.\n")
    current_state["game_running"] = False
    input("Type anything to go back to menu: ")


def can_murloc_build(current_state, argument):
    _quest_descriptions, quest_requirements, _quest_completion = quests(
        current_state, argument
    )
    item_count = 0
    for item_from_bag in current_state["bag"]:
        if item_from_bag in quest_requirements["new home"]:
            if (
                current_state["bag"][item_from_bag]
                > quest_requirements["new home"][item_from_bag]
            ):
                item_count += quest_requirements["new home"][item_from_bag]
                continue
            item_count += current_state["bag"][item_from_bag]
    return bool(
        current_state["current_location"] == "lagoon"
        and current_state["house_quest_received"]
        and item_count >= 7
    )


def can_murloc_finish_a_house(current_state, argument):
    _quest_descriptions, quest_requirements, _quest_completion = quests(
        current_state, argument
    )
    item_count = 0
    for item_from_bag in current_state["bag"]:
        if item_from_bag in quest_requirements["new home"]:
            if (
                current_state["bag"][item_from_bag]
                > quest_requirements["new home"][item_from_bag]
            ):
                item_count += quest_requirements["new home"][item_from_bag]
                continue
            item_count += current_state["bag"][item_from_bag]
    return item_count


def where_am_i(current_state, argument):
    print(f"\n{current_state['current_location']}\n")


def dance(current_state, argument):
    print("\nMrGlMrGl wiggles his fins. Nothing happens.\n")
    if "drop" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("drop")
    if "inspect" in current_state["unlocked_actions"]:
        current_state["unlocked_actions"].remove("inspect")


def joke(current_state, argument):
    print("\nTelling a joke. Ha-ha-ha\n")


def locs(current_state, argument):
    print(current_state["where_murloc_can_go"])


def quit_game(current_state=None, argument=None):
    print("\nMrGlMrGl: MrgArh! <'Bye!'>\n")
    if current_state is not None:
        current_state["game_running"] = False
    return "quit_the_game"


def items_descriptions(current_state, argument):
    descriptions = {
        "strange recipe": "strange recipe description. 6 bamboo, 4 reed, 5 stones, 2 rope, 4 shells.",
        "shell": "shell description",
        "stone": "stone description",
        "rope": "rope description",
        "bamboo": "bamboo description",
        "reed": "reed description",
    }
    return descriptions[argument]


def wrong_input_reply():
    messages = [
        "Wrong input message 1",
        "Wrong input message 2",
        "Wrong input message 3",
        "Wrong input message 4",
        "Wrong input message 5",
        "Wrong input message 6",
    ]
    return random.choice(messages)


if __name__ == "__main__":
    main()
